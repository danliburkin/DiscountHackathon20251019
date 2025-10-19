#!/usr/bin/env python3
"""
Simple test server for Banking Insights
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI(title="Banking Insights Test Server")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "Test server is running"}

@app.post("/api/v1/sessions/{session_id}/insights/generate")
async def generate_insights(session_id: str):
    """Mock insights endpoint"""
    return {
        "executive_summary": "Test mode: Banking insights analysis completed. This is sample data for testing purposes.",
        "cash_flow_analysis": {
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
        "spending_analysis": {
            "total_spending": 144000,
            "categories": {
                "office_supplies": {"total": 5000, "percentage": 3.5, "count": 25, "average": 200},
                "travel": {"total": 15000, "percentage": 10.4, "count": 30, "average": 500},
                "marketing": {"total": 8000, "percentage": 5.6, "count": 20, "average": 400}
            },
            "largest_category": "travel",
            "international_percentage": 25.0
        },
        "financial_ratios": {
            "working_capital_ratio": 1.2,
            "revenue_volatility": 0.15,
            "growth_rate": 15.0,
            "expense_to_revenue_ratio": 0.87
        },
        "recommendations": [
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
        "risk_assessment": {
            "risk_rating": "low",
            "credit_score_equivalent": 750,
            "key_strengths": ["Growing revenue", "Stable expenses", "Good cash flow"],
            "key_concerns": ["Limited credit history"],
            "recommended_credit_limit": 100000,
            "collateral_recommendation": "Standard business assets",
            "monitoring_frequency": "quarterly"
        }
    }

@app.get("/api/v1/sessions/{session_id}/insights/report")
async def download_report(session_id: str):
    """Mock report download endpoint"""
    return {"message": "PDF report would be downloaded here", "session_id": session_id}

if __name__ == "__main__":
    print("Starting Banking Insights Test Server...")
    print("Server will be available at: http://localhost:8000")
    print("Test endpoint: http://localhost:8000/api/v1/sessions/test/insights/generate")
    print("=" * 60)
    
    uvicorn.run(app, host="localhost", port=8000)
