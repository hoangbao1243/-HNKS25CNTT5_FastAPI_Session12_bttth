from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from models import DocumentModel
from schemas import Document
Base.metadata.create_all(bind=engine)
app = FastAPI()


@app.get("/documents")
def get_documents(db: Session = Depends(get_db)):
    return db.query(DocumentModel).all()
@app.post("/documents")
def add_document(document: Document, db: Session = Depends(get_db)):
    new_document = DocumentModel(
        title=document.title,
        subject=document.subject,
        document_type=document.document_type,
        file_url=document.file_url)
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return new_document
@app.delete("/documents/{document_id}")
def delete_document(document_id: int, db: Session = Depends(get_db)):
    document = db.query(DocumentModel).filter(
        DocumentModel.id == document_id).first()
    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found")
    db.delete(document)
    db.commit()
    return {"message": "Document deleted successfully"}