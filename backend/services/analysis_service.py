"""
Business Intelligence Analysis Service
Analyzes reconciliation data to identify patterns and opportunities
"""

from typing import Dict, List
from datetime import datetime
import statistics


def analyze_cash_flow(transactions: List[Dict], documents: List[Dict]) -> Dict:
    """
    Analyze cash flow patterns and identify gaps
    
    Args:
        transactions: List of transaction dictionaries
        documents: List of document dictionaries
        
    Returns:
        Dictionary with cash flow analysis
    """
    # Group transactions by month
    monthly_data = {}
    
    for trans in transactions:
        month = datetime.fromisoformat(trans['date']).strftime('%Y-%m')
        if month not in monthly_data:
            monthly_data[month] = {"revenue": 0, "expenses": 0}
        
        if trans['amount'] > 0:
            monthly_data[month]['revenue'] += trans['amount']
        else:
            monthly_data[month]['expenses'] += abs(trans['amount'])
    
    # Calculate metrics
    months = sorted(monthly_data.keys())
    revenues = [monthly_data[m]['revenue'] for m in months]
    expenses = [monthly_data[m]['expenses'] for m in months]
    
    # Identify gaps (expenses > revenue)
    gaps = []
    for i, month in enumerate(months):
        net = revenues[i] - expenses[i]
        if net < 0:
            gaps.append({
                "month": month,
                "gap_amount": abs(net),
                "severity": "high" if abs(net) > revenues[i] * 0.3 else "medium"
            })
    
    # Calculate growth rate
    if len(revenues) > 1:
        growth_rate = ((revenues[-1] - revenues[0]) / revenues[0]) * 100 if revenues[0] > 0 else 0
    else:
        growth_rate = 0
    
    return {
        "monthly_revenue": revenues,
        "monthly_expenses": expenses,
        "cash_flow_gaps": gaps,
        "growth_rate": growth_rate,
        "average_monthly_revenue": statistics.mean(revenues) if revenues else 0,
        "average_monthly_expenses": statistics.mean(expenses) if expenses else 0,
        "months_analyzed": len(months)
    }


def analyze_spending_patterns(transactions: List[Dict], documents: List[Dict]) -> Dict:
    """
    Analyze spending patterns and categorize expenses
    
    Args:
        transactions: List of transaction dictionaries
        documents: List of document dictionaries
        
    Returns:
        Dictionary with spending analysis
    """
    # Categorize by vendor type
    categories = {
        "fuel": [],
        "utilities": [],
        "international": [],
        "supplies": [],
        "other": []
    }
    
    # Keywords for categorization
    fuel_keywords = ['דלק', 'fuel', 'gas', 'פז', 'paz']
    utilities_keywords = ['חשמל', 'electric', 'בזק', 'bezeq', 'telecom']
    international_keywords = ['microsoft', 'amazon', 'google', 'apple']
    
    for doc in documents:
        vendor = (doc.get('vendor') or '').lower()
        amount = doc.get('amount', 0)
        
        if not amount:
            continue
            
        # Simple categorization
        if any(word in vendor for word in fuel_keywords):
            categories['fuel'].append(amount)
        elif any(word in vendor for word in utilities_keywords):
            categories['utilities'].append(amount)
        elif any(word in vendor for word in international_keywords):
            categories['international'].append(amount)
        else:
            categories['other'].append(amount)
    
    # Calculate category totals and percentages
    total_spending = sum([sum(cat) for cat in categories.values()])
    
    category_breakdown = {}
    for cat, amounts in categories.items():
        total = sum(amounts)
        category_breakdown[cat] = {
            "total": total,
            "percentage": (total / total_spending * 100) if total_spending > 0 else 0,
            "count": len(amounts),
            "average": statistics.mean(amounts) if amounts else 0
        }
    
    return {
        "total_spending": total_spending,
        "categories": category_breakdown,
        "largest_category": max(category_breakdown.items(), key=lambda x: x[1]['total'])[0] if category_breakdown else None,
        "international_percentage": category_breakdown.get('international', {}).get('percentage', 0)
    }


def calculate_financial_ratios(analysis_data: Dict) -> Dict:
    """
    Calculate key financial ratios for credit assessment
    
    Args:
        analysis_data: Combined analysis data
        
    Returns:
        Dictionary with financial ratios
    """
    avg_revenue = analysis_data['cash_flow']['average_monthly_revenue']
    avg_expenses = analysis_data['cash_flow']['average_monthly_expenses']
    
    # Working capital proxy (simplified)
    working_capital_ratio = avg_revenue / avg_expenses if avg_expenses > 0 else 0
    
    # Cash flow volatility
    revenues = analysis_data['cash_flow']['monthly_revenue']
    revenue_volatility = statistics.stdev(revenues) if len(revenues) > 1 else 0
    
    return {
        "working_capital_ratio": working_capital_ratio,
        "revenue_volatility": revenue_volatility,
        "growth_rate": analysis_data['cash_flow']['growth_rate'],
        "expense_to_revenue_ratio": avg_expenses / avg_revenue if avg_revenue > 0 else 0
    }

