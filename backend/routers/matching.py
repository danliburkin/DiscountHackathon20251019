"""
Matching Router - Handle transaction-document matching endpoints.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Optional

from utils.supabase_client import get_supabase_client
from services.matching_service import (
    match_transactions_to_documents,
    create_manual_match,
    calculate_match_summary
)

router = APIRouter(prefix="/api/v1/sessions", tags=["matching"])


class MatchingOptions(BaseModel):
    """Request model for matching options."""
    tolerance_days: int = 14
    amount_tolerance: float = 0.01
    use_fuzzy_matching: bool = True


class ManualMatchRequest(BaseModel):
    """Request model for manual matching."""
    transaction_id: str
    document_id: str


class MatchingResponse(BaseModel):
    """Response model for matching results."""
    summary: Dict
    matches: List[Dict]
    unmatched_transactions: List[Dict]
    orphaned_documents: List[Dict]


@router.post("/{session_id}/matching/run", response_model=MatchingResponse)
async def run_matching(
    session_id: str,
    options: Optional[MatchingOptions] = None
):
    """
    Run automatic matching algorithm on transactions and documents.
    
    Args:
        session_id: UUID of the session
        options: Matching algorithm options
        
    Returns:
        MatchingResponse with matches, unmatched items, and summary
    """
    try:
        supabase = get_supabase_client()
        
        # Verify session exists
        session_result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        if not session_result.data or len(session_result.data) == 0:
            raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
        
        # Get all transactions
        trans_result = supabase.table("transactions")\
            .select("*")\
            .eq("session_id", session_id)\
            .execute()
        transactions = trans_result.data if trans_result.data else []
        
        # Get all completed documents
        docs_result = supabase.table("documents")\
            .select("*")\
            .eq("session_id", session_id)\
            .eq("status", "completed")\
            .execute()
        documents = docs_result.data if docs_result.data else []
        
        if len(transactions) == 0:
            raise HTTPException(status_code=400, detail="No transactions found for this session")
        
        if len(documents) == 0:
            raise HTTPException(status_code=400, detail="No completed documents found for this session")
        
        # Set default options
        if options is None:
            options = MatchingOptions()
        
        # Run matching algorithm
        matches, unmatched_trans, orphaned_docs = match_transactions_to_documents(
            transactions,
            documents,
            tolerance_days=options.tolerance_days,
            amount_tolerance=options.amount_tolerance,
            use_fuzzy_matching=options.use_fuzzy_matching
        )
        
        # Delete existing matches for this session
        supabase.table("matches").delete().eq("session_id", session_id).execute()
        
        # Insert new matches into database
        if matches:
            match_records = [
                {
                    'session_id': session_id,
                    'transaction_id': match['transaction_id'],
                    'document_id': match['document_id'],
                    'confidence': match['confidence'],
                    'match_type': match['match_type'],
                    'created_by': 'system'
                }
                for match in matches
            ]
            
            supabase.table("matches").insert(match_records).execute()
        
        # Calculate summary
        summary = calculate_match_summary(
            len(transactions),
            matches,
            unmatched_trans,
            orphaned_docs
        )
        
        return MatchingResponse(
            summary=summary,
            matches=matches,
            unmatched_transactions=unmatched_trans,
            orphaned_documents=orphaned_docs
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error running matching: {str(e)}"
        )


@router.post("/{session_id}/matching/manual")
async def manual_match(
    session_id: str,
    request: ManualMatchRequest
):
    """
    Manually match a transaction to a document.
    
    Args:
        session_id: UUID of the session
        request: Manual match request with transaction_id and document_id
        
    Returns:
        Created match record
    """
    try:
        supabase = get_supabase_client()
        
        # Verify session exists
        session_result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        if not session_result.data or len(session_result.data) == 0:
            raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
        
        # Verify transaction exists
        trans_result = supabase.table("transactions")\
            .select("*")\
            .eq("id", request.transaction_id)\
            .eq("session_id", session_id)\
            .execute()
        if not trans_result.data or len(trans_result.data) == 0:
            raise HTTPException(status_code=404, detail="Transaction not found")
        
        # Verify document exists
        doc_result = supabase.table("documents")\
            .select("*")\
            .eq("id", request.document_id)\
            .eq("session_id", session_id)\
            .execute()
        if not doc_result.data or len(doc_result.data) == 0:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Check if match already exists
        existing = supabase.table("matches")\
            .select("*")\
            .eq("transaction_id", request.transaction_id)\
            .eq("document_id", request.document_id)\
            .execute()
        
        if existing.data and len(existing.data) > 0:
            raise HTTPException(status_code=400, detail="Match already exists")
        
        # Create manual match
        match_record = {
            'session_id': session_id,
            'transaction_id': request.transaction_id,
            'document_id': request.document_id,
            'confidence': 100,
            'match_type': 'manual',
            'created_by': 'user'
        }
        
        result = supabase.table("matches").insert(match_record).execute()
        
        if not result.data or len(result.data) == 0:
            raise HTTPException(status_code=500, detail="Failed to create match")
        
        return {
            'match_id': result.data[0]['id'],
            'message': 'Manual match created successfully'
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error creating manual match: {str(e)}"
        )


@router.delete("/{session_id}/matching/{match_id}")
async def unmatch(session_id: str, match_id: str):
    """
    Remove a match (unmatch transaction and document).
    
    Args:
        session_id: UUID of the session
        match_id: UUID of the match to delete
        
    Returns:
        Success message
    """
    try:
        supabase = get_supabase_client()
        
        # Verify match exists and belongs to this session
        match_result = supabase.table("matches")\
            .select("*")\
            .eq("id", match_id)\
            .eq("session_id", session_id)\
            .execute()
        
        if not match_result.data or len(match_result.data) == 0:
            raise HTTPException(status_code=404, detail="Match not found")
        
        # Delete the match
        supabase.table("matches").delete().eq("id", match_id).execute()
        
        return {
            'message': 'Match deleted successfully'
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting match: {str(e)}"
        )


@router.get("/{session_id}/matching")
async def get_matches(session_id: str):
    """
    Get all matches for a session.
    
    Args:
        session_id: UUID of the session
        
    Returns:
        List of matches with transaction and document data
    """
    try:
        supabase = get_supabase_client()
        
        # Verify session exists
        session_result = supabase.table("sessions").select("id").eq("id", session_id).execute()
        if not session_result.data or len(session_result.data) == 0:
            raise HTTPException(status_code=404, detail=f"Session {session_id} not found")
        
        # Get all matches
        matches_result = supabase.table("matches")\
            .select("*")\
            .eq("session_id", session_id)\
            .execute()
        
        matches = matches_result.data if matches_result.data else []
        
        # Enrich matches with transaction and document data
        enriched_matches = []
        for match in matches:
            # Get transaction
            trans_result = supabase.table("transactions")\
                .select("*")\
                .eq("id", match['transaction_id'])\
                .execute()
            
            # Get document
            doc_result = supabase.table("documents")\
                .select("*")\
                .eq("id", match['document_id'])\
                .execute()
            
            enriched_match = {
                **match,
                'transaction': trans_result.data[0] if trans_result.data else None,
                'document': doc_result.data[0] if doc_result.data else None
            }
            enriched_matches.append(enriched_match)
        
        return {
            'matches': enriched_matches
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving matches: {str(e)}"
        )





