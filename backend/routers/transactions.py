"""
Transactions Router - Handles transaction upload and retrieval endpoints.
"""
from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from pydantic import BaseModel
from typing import List, Dict, Optional
from services.csv_parser import parse_csv, validate_csv_size
from utils.supabase_client import get_supabase_client

router = APIRouter(prefix="/api/v1/sessions", tags=["transactions"])


class TransactionResponse(BaseModel):
    """Response model for transaction operations."""
    transaction_count: int
    total_debits: float
    total_credits: float
    date_range: Dict[str, str]
    transactions: List[Dict]


class TransactionsListResponse(BaseModel):
    """Response model for listing transactions."""
    transactions: List[Dict]


@router.post("/{session_id}/transactions/upload", response_model=TransactionResponse, status_code=201)
async def upload_transactions(
    session_id: str,
    file: UploadFile = File(...)
):
    """
    Upload and parse bank transactions CSV file.
    
    Args:
        session_id: UUID of the session
        file: CSV file containing transactions
        
    Returns:
        TransactionResponse: Parsed transactions and summary statistics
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
        
        # Validate file type
        if not file.filename.endswith(('.csv', '.txt')):
            raise HTTPException(
                status_code=400,
                detail="Invalid file type. Only CSV files are supported."
            )
        
        # Read file content
        file_content = await file.read()
        
        # Validate file size
        try:
            validate_csv_size(len(file_content), max_size_mb=10)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        
        # Parse CSV
        try:
            transactions, summary = parse_csv(file_content)
        except ValueError as e:
            raise HTTPException(
                status_code=400,
                detail=f"CSV parsing error: {str(e)}"
            )
        
        # Prepare transactions for database insertion
        db_transactions = []
        for transaction in transactions:
            db_transaction = {
                'session_id': session_id,
                'date': transaction['date'],
                'description': transaction['description'],
                'amount': transaction['amount'],
                'currency': 'ILS',
                'original_row': transaction['original_row']
            }
            
            # Add balance if available
            if 'balance' in transaction and transaction['balance'] is not None:
                db_transaction['balance'] = transaction['balance']
            
            db_transactions.append(db_transaction)
        
        # Insert transactions into database
        try:
            result = supabase.table("transactions").insert(db_transactions).execute()
            
            if not result.data:
                raise HTTPException(
                    status_code=500,
                    detail="Failed to insert transactions into database"
                )
            
            # Return inserted transactions with their IDs
            inserted_transactions = result.data
            
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Database error: {str(e)}"
            )
        
        # Return response with inserted transactions
        return TransactionResponse(
            transaction_count=summary['transaction_count'],
            total_debits=summary['total_debits'],
            total_credits=summary['total_credits'],
            date_range=summary['date_range'],
            transactions=inserted_transactions
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )


@router.get("/{session_id}/transactions", response_model=TransactionsListResponse)
async def get_transactions(session_id: str):
    """
    Retrieve all transactions for a session.
    
    Args:
        session_id: UUID of the session
        
    Returns:
        TransactionsListResponse: List of all transactions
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
        
        # Get all transactions for this session
        result = supabase.table("transactions")\
            .select("*")\
            .eq("session_id", session_id)\
            .order("date", desc=False)\
            .order("original_row", desc=False)\
            .execute()
        
        transactions = result.data if result.data else []
        
        return TransactionsListResponse(transactions=transactions)
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving transactions: {str(e)}"
        )

