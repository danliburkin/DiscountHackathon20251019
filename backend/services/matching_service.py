"""
Matching Service - Automatically match transactions to documents.
"""
from typing import List, Dict, Tuple
from datetime import datetime, timedelta
from difflib import SequenceMatcher


def calculate_text_similarity(text1: str, text2: str) -> float:
    """
    Calculate similarity between two text strings.
    
    Args:
        text1: First text string
        text2: Second text string
        
    Returns:
        Similarity ratio between 0 and 1
    """
    if not text1 or not text2:
        return 0.0
    
    return SequenceMatcher(None, text1.lower(), text2.lower()).ratio()


def match_transactions_to_documents(
    transactions: List[Dict],
    documents: List[Dict],
    tolerance_days: int = 14,
    amount_tolerance: float = 0.01,
    use_fuzzy_matching: bool = True
) -> Tuple[List[Dict], List[Dict], List[Dict]]:
    """
    Match transactions to documents based on amount, date, and optional text similarity.
    
    Args:
        transactions: List of transaction dictionaries
        documents: List of document dictionaries
        tolerance_days: Maximum days between document date and transaction date
        amount_tolerance: Maximum difference in amounts to consider a match
        use_fuzzy_matching: Whether to use text similarity for matching
        
    Returns:
        Tuple of (matches, unmatched_transactions, orphaned_documents)
    """
    matches = []
    matched_transaction_ids = set()
    matched_document_ids = set()
    
    # Sort transactions by date (newest first) for better matching
    sorted_transactions = sorted(
        transactions,
        key=lambda t: datetime.fromisoformat(t['date']) if isinstance(t['date'], str) else t['date'],
        reverse=True
    )
    
    # Match each transaction
    for transaction in sorted_transactions:
        if transaction['id'] in matched_transaction_ids:
            continue
        
        best_match = None
        best_confidence = 0
        
        # Get transaction date
        trans_date = datetime.fromisoformat(transaction['date']) if isinstance(transaction['date'], str) else transaction['date']
        trans_amount = abs(transaction['amount'])  # Use absolute value
        
        # Try to match with each document
        for document in documents:
            if document['id'] in matched_document_ids:
                continue
            
            # Skip if document has no amount
            if not document.get('amount'):
                continue
            
            doc_amount = float(document['amount'])
            
            # Check amount match (within tolerance)
            amount_diff = abs(trans_amount - doc_amount)
            if amount_diff > amount_tolerance:
                continue
            
            # Check date proximity
            if document.get('date'):
                try:
                    # Parse document date (DD/MM/YYYY format)
                    doc_date_parts = document['date'].split('/')
                    if len(doc_date_parts) == 3:
                        doc_date = datetime(
                            int(doc_date_parts[2]),  # year
                            int(doc_date_parts[1]),  # month
                            int(doc_date_parts[0])   # day
                        )
                        
                        # Transaction date should be on or after document date
                        if trans_date < doc_date:
                            continue
                        
                        # Check if within tolerance
                        date_diff = (trans_date - doc_date).days
                        if date_diff > tolerance_days:
                            continue
                    else:
                        # Invalid date format, skip date checking
                        date_diff = 0
                        doc_date = trans_date
                except (ValueError, IndexError):
                    # If date parsing fails, continue without date check
                    date_diff = 0
                    doc_date = trans_date
            else:
                # No document date, skip date checking
                date_diff = 0
                doc_date = trans_date
            
            # Calculate confidence score
            confidence = 80  # Base confidence for amount + date match
            
            # Exact amount match (within 0.01) boosts confidence
            if amount_diff < 0.01:
                confidence += 5
            
            # Same day match boosts confidence
            if date_diff == 0:
                confidence += 10
            elif date_diff <= 3:
                confidence += 5
            
            # Text similarity matching (vendor vs description)
            if use_fuzzy_matching:
                vendor = document.get('vendor', '')
                description = transaction.get('description', '')
                
                if vendor and description:
                    similarity = calculate_text_similarity(vendor, description)
                    
                    if similarity > 0.7:
                        confidence = 100  # Exact match
                    elif similarity > 0.5:
                        confidence += 10
                    elif similarity > 0.3:
                        confidence += 5
            
            # Cap confidence at 100
            confidence = min(confidence, 100)
            
            # Update best match if this is better
            if confidence > best_confidence:
                best_match = {
                    'document': document,
                    'confidence': confidence,
                    'amount_diff': amount_diff,
                    'date_diff': date_diff if 'date' in document and document['date'] else None
                }
                best_confidence = confidence
        
        # If we found a match, add it
        if best_match and best_confidence >= 70:  # Minimum confidence threshold
            match_type = 'exact' if best_confidence == 100 else 'fuzzy'
            
            matches.append({
                'transaction_id': transaction['id'],
                'document_id': best_match['document']['id'],
                'confidence': best_confidence,
                'match_type': match_type,
                'transaction': transaction,
                'document': best_match['document']
            })
            
            matched_transaction_ids.add(transaction['id'])
            matched_document_ids.add(best_match['document']['id'])
    
    # Get unmatched items
    unmatched_transactions = [
        t for t in transactions 
        if t['id'] not in matched_transaction_ids
    ]
    
    orphaned_documents = [
        d for d in documents 
        if d['id'] not in matched_document_ids
    ]
    
    return matches, unmatched_transactions, orphaned_documents


def create_manual_match(
    transaction: Dict,
    document: Dict
) -> Dict:
    """
    Create a manual match between a transaction and document.
    
    Args:
        transaction: Transaction dictionary
        document: Document dictionary
        
    Returns:
        Match dictionary with 100% confidence
    """
    return {
        'transaction_id': transaction['id'],
        'document_id': document['id'],
        'confidence': 100,
        'match_type': 'manual',
        'transaction': transaction,
        'document': document
    }


def calculate_match_summary(
    total_transactions: int,
    matches: List[Dict],
    unmatched_transactions: List[Dict],
    orphaned_documents: List[Dict]
) -> Dict:
    """
    Calculate summary statistics for matching results.
    
    Args:
        total_transactions: Total number of transactions
        matches: List of matches
        unmatched_transactions: List of unmatched transactions
        orphaned_documents: List of orphaned documents
        
    Returns:
        Summary dictionary
    """
    matched_count = len(matches)
    unmatched_count = len(unmatched_transactions)
    orphaned_count = len(orphaned_documents)
    
    # Calculate match percentage
    match_percentage = round((matched_count / total_transactions * 100), 1) if total_transactions > 0 else 0
    
    # Count by confidence level
    exact_matches = len([m for m in matches if m['confidence'] == 100])
    high_confidence = len([m for m in matches if 90 <= m['confidence'] < 100])
    medium_confidence = len([m for m in matches if 70 <= m['confidence'] < 90])
    
    return {
        'total_transactions': total_transactions,
        'matched': matched_count,
        'unmatched': unmatched_count,
        'orphaned_documents': orphaned_count,
        'match_percentage': match_percentage,
        'exact_matches': exact_matches,
        'high_confidence_matches': high_confidence,
        'medium_confidence_matches': medium_confidence
    }





