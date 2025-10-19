"""
Sessions Router - Handles session management endpoints.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from utils.supabase_client import get_supabase_client

router = APIRouter(prefix="/api/v1/sessions", tags=["sessions"])


class SessionResponse(BaseModel):
    """Response model for session creation."""
    session_id: str
    created_at: str
    expires_at: str


@router.post("", response_model=SessionResponse, status_code=201)
async def create_session():
    """
    Create a new reconciliation session.
    
    Returns:
        SessionResponse: Session details including ID and expiration
    """
    try:
        supabase = get_supabase_client()
        
        # Create new session in database
        result = supabase.table("sessions").insert({}).execute()
        
        if not result.data or len(result.data) == 0:
            raise HTTPException(
                status_code=500,
                detail="Failed to create session in database"
            )
        
        session = result.data[0]
        
        return SessionResponse(
            session_id=session['id'],
            created_at=session['created_at'],
            expires_at=session['expires_at']
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error creating session: {str(e)}"
        )


@router.delete("/{session_id}", status_code=204)
async def delete_session(session_id: str):
    """
    Delete a session and all associated data.
    
    Args:
        session_id: UUID of the session to delete
    """
    try:
        supabase = get_supabase_client()
        
        # Check if session exists
        result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        
        if not result.data or len(result.data) == 0:
            raise HTTPException(
                status_code=404,
                detail=f"Session {session_id} not found"
            )
        
        # Delete session (CASCADE will delete related transactions)
        supabase.table("sessions").delete().eq("id", session_id).execute()
        
        return None
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting session: {str(e)}"
        )


@router.get("/{session_id}")
async def get_session(session_id: str):
    """
    Get session details.
    
    Args:
        session_id: UUID of the session
        
    Returns:
        Session details
    """
    try:
        supabase = get_supabase_client()
        
        result = supabase.table("sessions").select("*").eq("id", session_id).execute()
        
        if not result.data or len(result.data) == 0:
            raise HTTPException(
                status_code=404,
                detail=f"Session {session_id} not found"
            )
        
        return result.data[0]
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving session: {str(e)}"
        )

