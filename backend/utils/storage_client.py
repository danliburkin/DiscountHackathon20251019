"""
Supabase Storage Client - Handle file uploads to Supabase Storage.
"""
import os
from typing import Optional, Dict
from supabase import Client
from utils.supabase_client import get_supabase_client


STORAGE_BUCKET = "recon-documents"


def upload_file_to_storage(
    session_id: str,
    file_content: bytes,
    filename: str,
    content_type: str
) -> Dict[str, any]:
    """
    Upload file to Supabase Storage.
    
    Args:
        session_id: Session UUID
        file_content: Raw file bytes
        filename: Original filename
        content_type: MIME type
        
    Returns:
        Dictionary with file_url and storage_path
        
    Raises:
        Exception: If upload fails
    """
    try:
        supabase: Client = get_supabase_client()
        
        # Create file path: {session_id}/documents/{filename}
        storage_path = f"{session_id}/documents/{filename}"
        
        # Upload to storage
        result = supabase.storage.from_(STORAGE_BUCKET).upload(
            path=storage_path,
            file=file_content,
            file_options={"content-type": content_type}
        )
        
        # Get public URL
        file_url = supabase.storage.from_(STORAGE_BUCKET).get_public_url(storage_path)
        
        return {
            "file_url": file_url,
            "storage_path": storage_path,
            "error": None
        }
        
    except Exception as e:
        # If bucket doesn't exist or upload fails, return error
        # For MVP, we can work without storage and just process files
        return {
            "file_url": None,
            "storage_path": None,
            "error": f"Storage upload failed: {str(e)}. File processed without storage."
        }


def delete_file_from_storage(storage_path: str) -> bool:
    """
    Delete file from Supabase Storage.
    
    Args:
        storage_path: Path to file in storage
        
    Returns:
        True if deleted successfully, False otherwise
    """
    try:
        supabase: Client = get_supabase_client()
        
        supabase.storage.from_(STORAGE_BUCKET).remove([storage_path])
        
        return True
        
    except Exception as e:
        print(f"Error deleting file from storage: {e}")
        return False


def get_signed_url(storage_path: str, expires_in: int = 3600) -> Optional[str]:
    """
    Get a signed URL for private file access.
    
    Args:
        storage_path: Path to file in storage
        expires_in: URL expiration time in seconds (default 1 hour)
        
    Returns:
        Signed URL or None if error
    """
    try:
        supabase: Client = get_supabase_client()
        
        result = supabase.storage.from_(STORAGE_BUCKET).create_signed_url(
            storage_path, 
            expires_in
        )
        
        return result.get("signedURL")
        
    except Exception as e:
        print(f"Error creating signed URL: {e}")
        return None





