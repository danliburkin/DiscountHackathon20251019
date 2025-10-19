#!/usr/bin/env python3
"""
Start the server with Banking Insights enabled
"""

import os
import uvicorn

# Set environment variables
os.environ['GEMINI_API_KEY'] = 'test-key'
os.environ['SUPABASE_URL'] = 'https://test.supabase.co'
os.environ['SUPABASE_KEY'] = 'test-key'
os.environ['PORT'] = '8000'
os.environ['ALLOWED_ORIGINS'] = 'http://localhost:5173,http://localhost:3000'

if __name__ == "__main__":
    print("🚀 Starting Banking Insights Server...")
    print("📍 Server will be available at: http://localhost:8000")
    print("📚 API docs will be available at: http://localhost:8000/api/docs")
    print("🔍 Insights endpoint: http://localhost:8000/api/v1/sessions/{session_id}/insights/generate")
    print("=" * 60)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
