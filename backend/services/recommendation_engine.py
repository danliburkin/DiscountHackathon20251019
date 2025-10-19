"""
Banking Product Recommendation Engine
Maps business patterns to appropriate banking products
"""

from typing import Dict, List


# Product catalog for Israeli/US banks
BANKING_PRODUCTS = {
    "revolving_credit": {
        "name_en": "Revolving Credit Line",
        "name_he": "מסגרת אשראי חוזרת",
        "description_en": "Flexible credit line for managing cash flow gaps",
        "description_he": "מסגרת אשראי גמישה לניהול פערי תזרים",
        "use_case": "cash_flow_gaps",
        "interest_rate_range": "Prime + 2-4%"
    },
    "documentary_credit": {
        "name_en": "Documentary Credit (Letter of Credit)",
        "name_he": "אשראי דוקומנטרי",
        "description_en": "Secure payment method for international trade",
        "description_he": "אמצעי תשלום מאובטח למסחר בינלאומי",
        "use_case": "international_trade",
        "fees": "0.5-2% of transaction value"
    },
    "term_loan": {
        "name_en": "Business Term Loan",
        "name_he": "הלוואה עסקית",
        "description_en": "Fixed-term financing for expansion or major purchases",
        "description_he": "מימון לטווח קבוע להרחבה או רכישות גדולות",
        "use_case": "growth_capital",
        "interest_rate_range": "Prime + 1-3%"
    },
    "supplier_financing": {
        "name_en": "Supplier/Trade Financing",
        "name_he": "מימון ספקים",
        "description_en": "Extended payment terms for suppliers",
        "description_he": "תנאי תשלום מורחבים לספקים",
        "use_case": "supplier_concentration",
        "interest_rate_range": "Prime + 1.5-3%"
    },
    "fx_hedging": {
        "name_en": "Foreign Exchange Hedging",
        "name_he": "גידור מט\"ח",
        "description_en": "Protect against currency fluctuation",
        "description_he": "הגנה מפני תנודות שער",
        "use_case": "international_exposure",
        "fees": "Based on notional amount"
    },
    "merchant_services": {
        "name_en": "Enhanced Merchant Services",
        "name_he": "שירותי סליקה מתקדמים",
        "description_en": "Lower fees, faster settlement for card payments",
        "description_he": "עמלות מופחתות, סליקה מהירה יותר",
        "use_case": "high_card_volume",
        "typical_savings": "0.2-0.5% per transaction"
    }
}


def generate_recommendations(
    cash_flow_analysis: Dict,
    spending_analysis: Dict,
    financial_ratios: Dict,
    documents: List[Dict]
) -> List[Dict]:
    """
    Generate personalized banking product recommendations
    
    Args:
        cash_flow_analysis: Cash flow analysis results
        spending_analysis: Spending pattern analysis
        financial_ratios: Financial ratio calculations
        documents: List of processed documents
        
    Returns:
        List of recommendation dictionaries with product details, reasoning, and priority
    """
    recommendations = []
    
    # Rule 1: Cash flow gaps → Revolving credit
    if cash_flow_analysis['cash_flow_gaps']:
        total_gap = sum([g['gap_amount'] for g in cash_flow_analysis['cash_flow_gaps']])
        avg_gap = total_gap / len(cash_flow_analysis['cash_flow_gaps'])
        
        recommendations.append({
            "product": BANKING_PRODUCTS['revolving_credit'],
            "priority": "high",
            "reasoning": f"Identified {len(cash_flow_analysis['cash_flow_gaps'])} months with cash flow gaps averaging ₪{avg_gap:,.0f}",
            "recommended_amount": avg_gap * 2,  # 2x average gap
            "expected_benefit": "Smooth cash flow, avoid late payments, maintain credit score",
            "regulatory_notes": "Subject to credit approval, collateral may be required (Israel: Banking Supervision Directive 411; USA: ECOA compliance)"
        })
    
    # Rule 2: High growth + positive cash flow → Term loan for expansion
    if (financial_ratios['growth_rate'] > 10 and 
        financial_ratios['working_capital_ratio'] > 1.1):
        
        annual_revenue = cash_flow_analysis['average_monthly_revenue'] * 12
        
        recommendations.append({
            "product": BANKING_PRODUCTS['term_loan'],
            "priority": "medium",
            "reasoning": f"Strong growth rate ({financial_ratios['growth_rate']:.1f}% MoM) with healthy working capital ratio ({financial_ratios['working_capital_ratio']:.2f})",
            "recommended_amount": annual_revenue * 0.25,  # 25% of annual revenue
            "expected_benefit": "Fund expansion, hire staff, increase inventory capacity",
            "regulatory_notes": "Requires business plan and financial projections"
        })
    
    # Rule 3: International transactions → Documentary credit + FX hedging
    if spending_analysis['categories']['international']['percentage'] > 15:
        intl_total = spending_analysis['categories']['international']['total']
        
        recommendations.append({
            "product": BANKING_PRODUCTS['documentary_credit'],
            "priority": "high",
            "reasoning": f"{spending_analysis['categories']['international']['percentage']:.1f}% of spending is international (₪{intl_total:,.0f})",
            "recommended_amount": intl_total,
            "expected_benefit": "Reduce payment risk, secure better supplier terms, protect from fraud",
            "regulatory_notes": "Requires international trade documentation (UCP 600 compliance)"
        })
        
        recommendations.append({
            "product": BANKING_PRODUCTS['fx_hedging'],
            "priority": "medium",
            "reasoning": "Significant FX exposure from international suppliers",
            "recommended_amount": intl_total,
            "expected_benefit": "Lock in exchange rates, budget certainty, protect profit margins",
            "regulatory_notes": "Requires FX risk assessment and hedging policy"
        })
    
    # Rule 4: Low working capital → Supplier financing
    if (financial_ratios['working_capital_ratio'] < 1.2 and 
        financial_ratios['working_capital_ratio'] > 0):
        
        avg_monthly_expenses = cash_flow_analysis['average_monthly_expenses']
        
        recommendations.append({
            "product": BANKING_PRODUCTS['supplier_financing'],
            "priority": "medium",
            "reasoning": f"Low working capital ratio ({financial_ratios['working_capital_ratio']:.2f}) indicates tight cash management",
            "recommended_amount": avg_monthly_expenses * 1.5,
            "expected_benefit": "Extended payment terms, preserve cash, strengthen supplier relationships",
            "regulatory_notes": "Subject to supplier agreements and credit limits"
        })
    
    # Sort by priority
    priority_order = {"high": 1, "medium": 2, "low": 3}
    recommendations.sort(key=lambda x: priority_order[x['priority']])
    
    return recommendations

