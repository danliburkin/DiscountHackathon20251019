"""
Documents Router - Handle document upload, OCR, and LLM extraction endpoints.
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime
import uuid

from utils.supabase_client import get_supabase_client
from utils.storage_client import upload_file_to_storage
from services.ocr_service import extract_text_from_pdf, get_file_type
from services.gemini_service import extract_document_data, extract_from_image_with_gemini_vision
def parse_document_date(date_str: str) -> Optional[str]:
    """
    Parse DD/MM/YYYY date format to ISO format (YYYY-MM-DD).
    
    Args:
        date_str: Date string in DD/MM/YYYY format
        
    Returns:
        ISO format date string or None if parsing fails
    """
    if not date_str:
        return None
    
    try:
        # Parse DD/MM/YYYY format
        parts = date_str.split('/')
        if len(parts) == 3:
            day, month, year = parts
            # Convert to ISO format YYYY-MM-DD
            return f"{year}-{month.zfill(2)}-{day.zfill(2)}"
    except Exception:
        pass
    
    return None

router = APIRouter(prefix="/api/v1/sessions", tags=["documents"])


class DocumentResponse(BaseModel):
    """Response model for document operations."""
    document_id: str
    filename: str
    file_type: str
    file_url: Optional[str]
    file_size: int
    status: str
    ocr_text: Optional[str]
    vendor: Optional[str]
    amount: Optional[float]
    currency: Optional[str]
    date: Optional[str]
    description: Optional[str]
    document_type: Optional[str]
    confidence: Optional[int]
    error_message: Optional[str]
    created_at: str
    processed_at: Optional[str]


class DocumentsListResponse(BaseModel):
    """Response model for listing documents."""
    documents: List[DocumentResponse]


class DocumentUploadResponse(BaseModel):
    """Response model for document upload."""
    job_id: str
    files_queued: int
    message: str
    documents: List[DocumentResponse]


async def process_document(
    document_id: str,
    file_content: bytes,
    filename: str,
    file_type: str
):
    """
    Background task to process document (OCR + LLM extraction).
    
    Args:
        document_id: UUID of the document record
        file_content: Raw file bytes
        filename: Original filename
        file_type: Type of file (image/pdf)
    """
    try:
        supabase = get_supabase_client()
        
        # Update status to processing
        supabase.table("documents").update({
            "status": "processing"
        }).eq("id", document_id).execute()
        
        # Step 1: OCR - Extract text
        if file_type == "image":
            # Use Gemini Vision for combined OCR + extraction (faster, single API call)
            result = extract_from_image_with_gemini_vision(file_content, filename)
            
            ocr_text = result.get("ocr_text", "")
            extracted = result
            
        elif file_type == "pdf":
            # Extract from PDF using Gemini Vision (same as images)
            pdf_result = extract_text_from_pdf(file_content, filename)
            
            ocr_text = pdf_result.get("ocr_text", "")
            extracted = pdf_result  # Use the full extraction result from Gemini Vision
            
            # If extraction failed, set defaults
            if not extracted.get("vendor") and not extracted.get("amount"):
                extracted = {
                    "vendor": None,
                    "amount": None,
                    "currency": "ILS",
                    "date": None,
                    "description": None,
                    "document_type": "other",
                    "confidence": 0,
                    "error": pdf_result.get("error")
                }
        else:
            ocr_text = ""
            extracted = {
                "vendor": None,
                "amount": None,
                "currency": "ILS",
                "date": None,
                "description": None,
                "document_type": "other",
                "confidence": 0,
                "error": "Unsupported file type"
            }
        
        # Update document with extracted data
        update_data = {
            "status": "completed" if not extracted.get("error") else "failed",
            "ocr_text": ocr_text,
            "vendor": extracted.get("vendor"),
            "amount": extracted.get("amount"),
            "currency": extracted.get("currency", "ILS"),
            "date": parse_document_date(extracted.get("date")),
            "description": extracted.get("description"),
            "document_type": extracted.get("document_type", "other"),
            "confidence": extracted.get("confidence", 0),
            "error_message": extracted.get("error"),
            "processed_at": datetime.now().isoformat()
        }
        
        supabase.table("documents").update(update_data).eq("id", document_id).execute()
        
    except Exception as e:
        # Update status to failed
        supabase = get_supabase_client()
        supabase.table("documents").update({
            "status": "failed",
            "error_message": str(e),
            "processed_at": datetime.now().isoformat()
        }).eq("id", document_id).execute()


@router.post("/{session_id}/documents/upload", response_model=DocumentUploadResponse, status_code=202)
async def upload_documents(
    session_id: str,
    background_tasks: BackgroundTasks,
    files: List[UploadFile] = File(...)
):
    """
    Upload documents (images, PDFs) for OCR and extraction.
    Processing happens in background.
    
    Args:
        session_id: UUID of the session
        background_tasks: FastAPI background tasks
        files: List of uploaded files
        
    Returns:
        DocumentUploadResponse with job_id and queued files count
    """
    try:
        # Verify session exists
        supabase = get_supabase_client()
        session_result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        
        if not session_result.data or len(session_result.data) == 0:
            raise HTTPException(
                status_code=404,
                detail=f"Session {session_id} not found"
            )
        
        # Validate file types and sizes
        max_file_size = 50 * 1024 * 1024  # 50MB
        allowed_types = ['image/jpeg', 'image/jpg', 'image/png', 'image/gif', 'application/pdf']
        
        job_id = str(uuid.uuid4())
        documents = []
        
        for file in files:
            # Validate file type
            if file.content_type not in allowed_types:
                raise HTTPException(
                    status_code=400,
                    detail=f"File type {file.content_type} not supported. Allowed: JPG, PNG, GIF, PDF"
                )
            
            # Read file content
            file_content = await file.read()
            file_size = len(file_content)
            
            # Validate file size
            if file_size > max_file_size:
                raise HTTPException(
                    status_code=400,
                    detail=f"File {file.filename} exceeds 50MB limit"
                )
            
            # Determine file type
            file_type = get_file_type(file.filename)
            
            # Create document record
            document_id = str(uuid.uuid4())
            
            # Try to upload to storage (optional - works without it)
            storage_result = upload_file_to_storage(
                session_id,
                file_content,
                f"{document_id}_{file.filename}",
                file.content_type
            )
            
            # Insert document record
            document_data = {
                "id": document_id,
                "session_id": session_id,
                "filename": file.filename,
                "file_type": file_type,
                "file_url": storage_result.get("file_url"),
                "file_size": file_size,
                "status": "pending"
            }
            
            result = supabase.table("documents").insert(document_data).execute()
            
            if result.data and len(result.data) > 0:
                doc = result.data[0]
                documents.append(DocumentResponse(
                    document_id=doc["id"],
                    filename=doc["filename"],
                    file_type=doc["file_type"],
                    file_url=doc.get("file_url"),
                    file_size=doc["file_size"],
                    status=doc["status"],
                    ocr_text=None,
                    vendor=None,
                    amount=None,
                    currency=None,
                    date=None,
                    description=None,
                    document_type=None,
                    confidence=None,
                    error_message=None,
                    created_at=doc["created_at"],
                    processed_at=None
                ))
                
                # Add background processing task
                background_tasks.add_task(
                    process_document,
                    document_id,
                    file_content,
                    file.filename,
                    file_type
                )
        
        return DocumentUploadResponse(
            job_id=job_id,
            files_queued=len(files),
            message="Processing started",
            documents=documents
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error uploading documents: {str(e)}"
        )


@router.get("/{session_id}/documents", response_model=DocumentsListResponse)
async def get_documents(session_id: str):
    """
    Get all documents for a session.
    
    Args:
        session_id: UUID of the session
        
    Returns:
        DocumentsListResponse with list of documents
    """
    try:
        supabase = get_supabase_client()
        
        # Verify session exists
        session_result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        
        if not session_result.data or len(session_result.data) == 0:
            raise HTTPException(
                status_code=404,
                detail=f"Session {session_id} not found"
            )
        
        # Get all documents
        result = supabase.table("documents")\
            .select("*")\
            .eq("session_id", session_id)\
            .order("created_at", desc=True)\
            .execute()
        
        documents = [
            DocumentResponse(
                document_id=doc["id"],
                filename=doc["filename"],
                file_type=doc.get("file_type"),
                file_url=doc.get("file_url"),
                file_size=doc.get("file_size", 0),
                status=doc["status"],
                ocr_text=doc.get("ocr_text"),
                vendor=doc.get("vendor"),
                amount=doc.get("amount"),
                currency=doc.get("currency"),
                date=doc.get("date"),
                description=doc.get("description"),
                document_type=doc.get("document_type"),
                confidence=doc.get("confidence"),
                error_message=doc.get("error_message"),
                created_at=doc["created_at"],
                processed_at=doc.get("processed_at")
            )
            for doc in (result.data if result.data else [])
        ]
        
        return DocumentsListResponse(documents=documents)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving documents: {str(e)}"
        )

