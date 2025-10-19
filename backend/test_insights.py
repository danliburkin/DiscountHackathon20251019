#!/usr/bin/env python3
"""
Test script for Banking Insights functionality
"""

import os
import sys
sys.path.append('.')

# Set environment variables for testing
os.environ['GEMINI_API_KEY'] = 'test-key'
os.environ['SUPABASE_URL'] = 'https://test.supabase.co'
os.environ['SUPABASE_KEY'] = 'test-key'

def test_insights_import():
    """Test if insights module can be imported"""
    try:
        from routers.insights import router
        print("✅ Insights router imported successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to import insights router: {e}")
        return False

async def test_insights_endpoint():
    """Test the insights endpoint logic"""
    try:
        from routers.insights import generate_insights
        from fastapi import HTTPException
        
        # Test with mock session ID
        session_id = "test-session-123"
        
        # This should work in test mode
        result = await generate_insights(session_id)
        print("✅ Insights generation successful")
        print(f"   Executive summary: {result.executive_summary[:50]}...")
        return True
        
    except Exception as e:
        print(f"❌ Failed to generate insights: {e}")
        return False

def test_services():
    """Test individual services"""
    try:
        from services.analysis_service import analyze_cash_flow, analyze_spending_patterns, calculate_financial_ratios
        from services.recommendation_engine import generate_recommendations
        from services.ai_insights_service import generate_executive_summary, generate_risk_assessment
        from services.report_generator import generate_banking_insights_report
        
        print("✅ All services imported successfully")
        return True
    except Exception as e:
        print(f"❌ Failed to import services: {e}")
        return False

async def main():
    print("🧪 Testing Banking Insights System...")
    print("=" * 50)
    
    # Test imports
    print("\n1. Testing service imports...")
    test_services()
    
    print("\n2. Testing insights router import...")
    test_insights_import()
    
    print("\n3. Testing insights endpoint...")
    await test_insights_endpoint()
    
    print("\n" + "=" * 50)
    print("🎉 Testing completed!")

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
