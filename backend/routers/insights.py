"""
Banking Insights Router - Generate AI-powered recommendations
"""

from fastapi import APIRouter, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel
from typing import Dict, List, Optional

from utils.supabase_client import get_supabase_client
from services.analysis_service import (
    analyze_cash_flow,
    analyze_spending_patterns,
    calculate_financial_ratios
)
from services.recommendation_engine import generate_recommendations
from services.ai_insights_service import (
    generate_executive_summary,
    generate_risk_assessment
)
from services.report_generator import generate_banking_insights_report

router = APIRouter(prefix="/api/v1/sessions", tags=["insights"])


class InsightsResponse(BaseModel):
    """Response model for insights generation"""
    executive_summary: str
    cash_flow_analysis: Dict
    spending_analysis: Dict
    financial_ratios: Dict
    recommendations: List[Dict]
    risk_assessment: Dict


@router.post("/{session_id}/insights/generate", response_model=InsightsResponse)
async def generate_insights(session_id: str):
    """
    Generate AI-powered banking insights and product recommendations
    
    Analyzes reconciliation data to identify:
    - Cash flow patterns and gaps
    - Spending behavior and categories
    - Financial health indicators
    - Credit risk profile
    
    Returns personalized banking product recommendations including:
    - Revolving credit lines
    - Documentary credits
    - Term loans
    - FX hedging
    - And more based on business needs
    
    Args:
        session_id: UUID of reconciliation session
        
    Returns:
        InsightsResponse with analysis, recommendations, and risk assessment
    """
    try:
        supabase = get_supabase_client()
        
        # If Supabase is not available, return mock data for testing
        if supabase is None:
            return InsightsResponse(
                executive_summary="Test mode: Banking insights analysis completed. This is sample data for testing purposes.",
                cash_flow_analysis={
                    "monthly_revenue": [50000, 55000, 60000],
                    "monthly_expenses": [45000, 47000, 52000],
                    "cash_flow_gaps": [
                        {"month": "2025-01", "gap_amount": -5000, "severity": "low"},
                        {"month": "2025-02", "gap_amount": 8000, "severity": "none"},
                        {"month": "2025-03", "gap_amount": 8000, "severity": "none"}
                    ],
                    "growth_rate": 15.0,
                    "average_monthly_revenue": 55000,
                    "average_monthly_expenses": 48000,
                    "months_analyzed": 3
                },
                spending_analysis={
                    "total_spending": 144000,
                    "categories": {
                        "office_supplies": {"total": 5000, "percentage": 3.5, "count": 25, "average": 200},
                        "travel": {"total": 15000, "percentage": 10.4, "count": 30, "average": 500},
                        "marketing": {"total": 8000, "percentage": 5.6, "count": 20, "average": 400}
                    },
                    "largest_category": "travel",
                    "international_percentage": 25.0
                },
                financial_ratios={
                    "working_capital_ratio": 1.2,
                    "revenue_volatility": 0.15,
                    "growth_rate": 15.0,
                    "expense_to_revenue_ratio": 0.87
                },
                recommendations=[
                    {
                        "product": {
                            "name_en": "Revolving Credit Line",
                            "name_he": "מסגרת אשראי חוזרת",
                            "description_en": "Flexible credit line for managing cash flow gaps",
                            "description_he": "מסגרת אשראי גמישה לניהול פערי תזרים",
                            "use_case": "cash_flow_gaps"
                        },
                        "priority": "high",
                        "reasoning": "Test mode: Based on cash flow analysis showing growth potential",
                        "recommended_amount": 100000,
                        "expected_benefit": "Improved cash flow management",
                        "regulatory_notes": "Standard banking regulations apply"
                    }
                ],
                risk_assessment={
                    "risk_rating": "low",
                    "credit_score_equivalent": 750,
                    "key_strengths": ["Growing revenue", "Stable expenses", "Good cash flow"],
                    "key_concerns": ["Limited credit history"],
                    "recommended_credit_limit": 100000,
                    "collateral_recommendation": "Standard business assets",
                    "monitoring_frequency": "quarterly"
                }
            )
        
        # Verify session exists
        session_result = supabase.table("sessions").select("*").eq("id", session_id).execute()
        if not session_result.data:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Get all transactions
        transactions_result = supabase.table("transactions")\
            .select("*")\
            .eq("session_id", session_id)\
            .execute()
        transactions = transactions_result.data or []
        
        # Get all completed documents
        documents_result = supabase.table("documents")\
            .select("*")\
            .eq("session_id", session_id)\
            .eq("status", "completed")\
            .execute()
        documents = documents_result.data or []
        
        # Get match statistics
        matches_result = supabase.table("matches")\
            .select("*")\
            .eq("session_id", session_id)\
            .execute()
        matches = matches_result.data or []
        
        # Validate sufficient data
        if not transactions or not documents:
            raise HTTPException(
                status_code=400,
                detail="Insufficient data for analysis. Please ensure both transactions and documents are uploaded and processed."
            )
        
        # Run financial analysis
        cash_flow_analysis = analyze_cash_flow(transactions, documents)
        spending_analysis = analyze_spending_patterns(transactions, documents)
        
        combined_analysis = {
            "cash_flow": cash_flow_analysis,
            "spending": spending_analysis
        }
        
        financial_ratios = calculate_financial_ratios(combined_analysis)
        combined_analysis["ratios"] = financial_ratios
        
        # Generate product recommendations
        recommendations = generate_recommendations(
            cash_flow_analysis,
            spending_analysis,
            financial_ratios,
            documents
        )
        
        # Prepare session metadata
        session_data = {
            "period": f"{cash_flow_analysis['months_analyzed']} months",
            "total_transactions": len(transactions),
            "total_documents": len(documents),
            "match_rate": (len(matches) / len(transactions) * 100) if transactions else 0
        }
        
        # Generate AI-powered insights
        executive_summary = generate_executive_summary(
            session_data,
            combined_analysis,
            recommendations
        )
        
        risk_assessment = generate_risk_assessment(combined_analysis)
        
        return InsightsResponse(
            executive_summary=executive_summary,
            cash_flow_analysis=cash_flow_analysis,
            spending_analysis=spending_analysis,
            financial_ratios=financial_ratios,
            recommendations=recommendations,
            risk_assessment=risk_assessment
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating insights: {str(e)}"
        )


@router.get("/{session_id}/insights/report")
async def download_insights_report(session_id: str):
    """
    Generate and download comprehensive PDF report
    
    Creates a professional banking insights report including:
    - Executive summary
    - Financial analysis
    - Product recommendations
    - Credit risk assessment
    - Regulatory disclaimers
    
    Args:
        session_id: UUID of reconciliation session
        
    Returns:
        PDF file for download
    """
    try:
        # First generate the insights (reuse logic)
        supabase = get_supabase_client()
        
        # If Supabase is not available, return test PDF
        if supabase is None:
            # Generate test PDF with mock data
            pdf_content = generate_banking_insights_report(
                session_data={"id": session_id, "created_at": "2025-10-19T10:00:00Z"},
                analysis={
                    "cash_flow": {"monthly_revenue": [50000, 55000, 60000], "monthly_expenses": [45000, 47000, 52000]},
                    "spending": {"total_spending": 144000, "categories": {}},
                    "ratios": {"working_capital_ratio": 1.2, "growth_rate": 15.0}
                },
                recommendations=[{
                    "product": {"name_he": "מסגרת אשראי חוזרת", "name_en": "Revolving Credit Line"},
                    "priority": "high",
                    "reasoning": "Test mode recommendation"
                }],
                executive_summary="Test mode: Banking insights analysis completed.",
                risk_assessment={"risk_rating": "low", "credit_score_equivalent": 750}
            )
            
            return Response(
                content=pdf_content,
                media_type="application/pdf",
                headers={"Content-Disposition": f"attachment; filename=banking_insights_{session_id}.pdf"}
            )
        
        # Verify session
        session_result = supabase.table("sessions").select("*").eq("id", session_id).execute()
        if not session_result.data:
            raise HTTPException(status_code=404, detail="Session not found")
        
        # Get data
        transactions_result = supabase.table("transactions").select("*").eq("session_id", session_id).execute()
        transactions = transactions_result.data or []
        
        documents_result = supabase.table("documents")\
            .select("*")\
            .eq("session_id", session_id)\
            .eq("status", "completed")\
            .execute()
        documents = documents_result.data or []
        
        matches_result = supabase.table("matches").select("*").eq("session_id", session_id).execute()
        matches = matches_result.data or []
        
        if not transactions or not documents:
            raise HTTPException(
                status_code=400,
                detail="Insufficient data for report generation"
            )
        
        # Run analysis
        cash_flow_analysis = analyze_cash_flow(transactions, documents)
        spending_analysis = analyze_spending_patterns(transactions, documents)
        
        combined_analysis = {
            "cash_flow": cash_flow_analysis,
            "spending": spending_analysis
        }
        
        financial_ratios = calculate_financial_ratios(combined_analysis)
        combined_analysis["ratios"] = financial_ratios
        
        recommendations = generate_recommendations(
            cash_flow_analysis,
            spending_analysis,
            financial_ratios,
            documents
        )
        
        session_data = {
            "period": f"{cash_flow_analysis['months_analyzed']} months",
            "total_transactions": len(transactions),
            "total_documents": len(documents),
            "match_rate": (len(matches) / len(transactions) * 100) if transactions else 0
        }
        
        executive_summary = generate_executive_summary(
            session_data,
            combined_analysis,
            recommendations
        )
        
        risk_assessment = generate_risk_assessment(combined_analysis)
        
        # Generate PDF
        pdf_bytes = generate_banking_insights_report(
            session_data,
            combined_analysis,
            recommendations,
            executive_summary,
            risk_assessment
        )
        
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f"attachment; filename=banking_insights_{session_id[:8]}.pdf"
            }
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error generating report: {str(e)}"
        )

