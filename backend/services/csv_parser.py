"""
CSV Parser Service - Handles parsing of bank transaction CSV files with Hebrew support.
"""
import io
import pandas as pd
from typing import List, Dict, Tuple
from datetime import datetime


def parse_csv(file_content: bytes) -> Tuple[List[Dict], Dict]:
    """
    Parse CSV file with Hebrew support and flexible format detection.
    
    Args:
        file_content: Raw bytes of the CSV file
        
    Returns:
        Tuple of (transactions_list, summary_dict)
        
    Raises:
        ValueError: If CSV cannot be parsed or has invalid format
    """
    # Try different encodings (Israeli banks often use windows-1255 or utf-8)
    encodings = ['utf-8', 'windows-1255', 'iso-8859-8']
    df = None
    
    for encoding in encodings:
        try:
            df = pd.read_csv(
                io.BytesIO(file_content),
                encoding=encoding,
                parse_dates=False  # Manual date parsing for DD/MM/YYYY
            )
            break
        except (UnicodeDecodeError, pd.errors.ParserError):
            continue
    
    if df is None:
        raise ValueError("Unable to decode CSV file. Please ensure it's in UTF-8 or Windows-1255 encoding.")
    
    # Normalize column names (Hebrew to English mapping)
    column_mapping = {
        'תאריך': 'date',
        'date': 'date',
        'Date': 'date',
        'תיאור': 'description',
        'תאור': 'description',
        'description': 'description',
        'Description': 'description',
        'סכום': 'amount',
        'amount': 'amount',
        'Amount': 'amount',
        'יתרה': 'balance',
        'balance': 'balance',
        'Balance': 'balance'
    }
    
    # Rename columns
    df.rename(columns={k: v for k, v in column_mapping.items() if k in df.columns}, inplace=True)
    
    # Validate required columns
    required_columns = ['date', 'description', 'amount']
    missing_columns = [col for col in required_columns if col not in df.columns]
    
    if missing_columns:
        raise ValueError(
            f"Missing required columns: {', '.join(missing_columns)}. "
            f"CSV must contain: תאריך (date), תיאור (description), סכום (amount)"
        )
    
    # Parse dates (Israeli format: DD/MM/YYYY)
    try:
        df['date'] = pd.to_datetime(df['date'], format='%d/%m/%Y', errors='coerce')
    except Exception as e:
        raise ValueError(f"Invalid date format. Expected DD/MM/YYYY format. Error: {str(e)}")
    
    # Check for invalid dates
    if df['date'].isna().any():
        invalid_rows = df[df['date'].isna()].index.tolist()
        raise ValueError(
            f"Invalid dates found in rows: {invalid_rows}. Please use DD/MM/YYYY format."
        )
    
    # Clean amounts (remove currency symbols like ₪, $, commas)
    df['amount'] = df['amount'].astype(str).str.replace(r'[₪$,\s]', '', regex=True)
    
    # Convert amounts to float
    try:
        df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    except Exception as e:
        raise ValueError(f"Invalid amount values. Error: {str(e)}")
    
    # Check for invalid amounts
    if df['amount'].isna().any():
        invalid_rows = df[df['amount'].isna()].index.tolist()
        raise ValueError(
            f"Invalid amounts found in rows: {invalid_rows}. Amounts must be numeric."
        )
    
    # Clean balance column if it exists
    if 'balance' in df.columns:
        df['balance'] = df['balance'].astype(str).str.replace(r'[₪$,\s]', '', regex=True)
        df['balance'] = pd.to_numeric(df['balance'], errors='coerce')
    
    # Convert date to ISO format (YYYY-MM-DD) for database storage
    df['date'] = df['date'].dt.strftime('%Y-%m-%d')
    
    # Add original row number for reference
    df['original_row'] = range(1, len(df) + 1)
    
    # Calculate summary statistics
    debits = df[df['amount'] < 0]['amount'].sum()
    credits = df[df['amount'] > 0]['amount'].sum()
    
    # Get date range
    date_range = {
        'start': df['date'].min(),
        'end': df['date'].max()
    }
    
    # Convert DataFrame to list of dictionaries
    transactions = df.to_dict('records')
    
    # Create summary
    summary = {
        'transaction_count': len(transactions),
        'total_debits': round(debits, 2),
        'total_credits': round(credits, 2),
        'date_range': date_range
    }
    
    return transactions, summary


def validate_csv_size(file_size: int, max_size_mb: int = 10) -> None:
    """
    Validate CSV file size.
    
    Args:
        file_size: Size of the file in bytes
        max_size_mb: Maximum allowed size in MB
        
    Raises:
        ValueError: If file size exceeds the limit
    """
    max_size_bytes = max_size_mb * 1024 * 1024
    
    if file_size > max_size_bytes:
        raise ValueError(
            f"File size ({file_size / 1024 / 1024:.2f} MB) exceeds maximum allowed size ({max_size_mb} MB)"
        )

