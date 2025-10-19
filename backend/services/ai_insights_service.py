"""
AI-Powered Narrative Insights Generator
Uses Gemini to create natural language analysis and recommendations
"""

import google.generativeai as genai
import os
import json
from typing import Dict, List


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def generate_executive_summary(
    session_data: Dict,
    analysis: Dict,
    recommendations: List[Dict]
) -> str:
    """
    Use AI to generate executive summary in natural language
    
    Args:
        session_data: Session metadata
        analysis: Combined analysis results
        recommendations: List of product recommendations
        
    Returns:
        Natural language executive summary
    """
    
    # Prepare data for AI
    context = f"""
You are a senior banking relationship manager analyzing a business client for potential banking products and services.

CLIENT DATA:
- Analysis Period: {session_data.get('period', 'N/A')}
- Total Transactions: {session_data.get('total_transactions', 0)}
- Total Documents: {session_data.get('total_documents', 0)}
- Match Rate: {session_data.get('match_rate', 0):.1f}%

FINANCIAL ANALYSIS:
- Average Monthly Revenue: ₪{analysis['cash_flow']['average_monthly_revenue']:,.0f}
- Average Monthly Expenses: ₪{analysis['cash_flow']['average_monthly_expenses']:,.0f}
- Growth Rate: {analysis['ratios']['growth_rate']:.1f}%
- Working Capital Ratio: {analysis['ratios']['working_capital_ratio']:.2f}
- Cash Flow Gaps: {len(analysis['cash_flow']['cash_flow_gaps'])} months identified

SPENDING BREAKDOWN:
- Total Spending: ₪{analysis['spending']['total_spending']:,.0f}
- Largest Category: {analysis['spending'].get('largest_category', 'N/A')}
- International Transactions: {analysis['spending']['international_percentage']:.1f}%

TOP PRODUCT RECOMMENDATIONS:
{chr(10).join([f"- {r['product']['name_en']} ({r['priority']} priority)" for r in recommendations[:3]])}

INSTRUCTIONS:
Write a professional executive summary (250-300 words) covering:
1. Business health overview (financial stability, growth trajectory)
2. Key strengths and opportunities identified
3. Areas of concern or risk (if any)
4. Strategic banking product recommendations

TONE: Professional, data-driven, actionable, relationship-focused
FORMAT: 3-4 paragraphs, no bullet points, conversational yet authoritative
LANGUAGE: Primarily English, mention Hebrew product names in parentheses where relevant
FOCUS: Value proposition for the client - how banking products solve their challenges

Do not include any headers or titles, just the summary text.
"""
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        response = model.generate_content(context)
        return response.text.strip()
    except Exception as e:
        return f"Error generating AI summary: {str(e)}. Using fallback summary based on {analysis['cash_flow']['months_analyzed']} months of data analysis."


def generate_risk_assessment(analysis: Dict) -> Dict:
    """
    AI-powered credit risk assessment
    
    Args:
        analysis: Combined analysis results
        
    Returns:
        Risk assessment dictionary
    """
    
    prompt = f"""
You are a credit risk analyst assessing a business client for banking products.

FINANCIAL METRICS:
- Working Capital Ratio: {analysis['ratios']['working_capital_ratio']:.2f} (>1.2 is healthy)
- Revenue Growth: {analysis['ratios']['growth_rate']:.1f}% (positive is good)
- Revenue Volatility: ₪{analysis['ratios']['revenue_volatility']:,.0f} (lower is better)
- Expense/Revenue Ratio: {analysis['ratios']['expense_to_revenue_ratio']:.2f} (<0.8 is healthy)
- Cash Flow Gaps: {len(analysis['cash_flow']['cash_flow_gaps'])} incidents (0 is ideal)

ASSESSMENT TASK:
Provide a comprehensive credit risk assessment in JSON format only.

RETURN THIS EXACT JSON STRUCTURE:
{{
    "risk_rating": "low|medium|high",
    "credit_score_equivalent": 750,
    "key_strengths": ["strength 1", "strength 2", "strength 3"],
    "key_concerns": ["concern 1", "concern 2"],
    "recommended_credit_limit": 500000,
    "collateral_recommendation": "unsecured|partial|secured",
    "monitoring_frequency": "quarterly|monthly"
}}

RATING GUIDELINES:
- low risk: WC ratio > 1.3, growth > 5%, few/no cash gaps
- medium risk: WC ratio 1.0-1.3, stable/modest growth
- high risk: WC ratio < 1.0, negative growth, frequent cash gaps

Return ONLY valid JSON, no markdown formatting, no additional text or explanation.
"""
    
    try:
        model = genai.GenerativeModel('gemini-2.0-flash-exp')
        response = model.generate_content(prompt)
        
        # Parse JSON response
        response_text = response.text.replace('```json\n', '').replace('\n```', '').replace('```', '').strip()
        risk_assessment = json.loads(response_text)
        
        return risk_assessment
    except Exception as e:
        # Fallback to rule-based assessment
        wc_ratio = analysis['ratios']['working_capital_ratio']
        growth = analysis['ratios']['growth_rate']
        gaps = len(analysis['cash_flow']['cash_flow_gaps'])
        
        if wc_ratio > 1.3 and growth > 5 and gaps <= 1:
            risk_rating = "low"
            credit_score = 750
        elif wc_ratio > 1.0 and growth >= 0:
            risk_rating = "medium"
            credit_score = 650
        else:
            risk_rating = "high"
            credit_score = 550
            
        return {
            "risk_rating": risk_rating,
            "credit_score_equivalent": credit_score,
            "key_strengths": ["Automated analysis in progress"],
            "key_concerns": ["Manual review recommended"],
            "recommended_credit_limit": analysis['cash_flow']['average_monthly_revenue'] * 2,
            "collateral_recommendation": "partial",
            "monitoring_frequency": "monthly",
            "error": str(e)
        }

