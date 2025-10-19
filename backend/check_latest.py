from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

result = supabase.table('documents').select('*').order('created_at', desc=True).limit(1).execute()
if result.data:
    d = result.data[0]
    print(f"Filename: {d.get('filename')}")
    print(f"Status: {d.get('status')}")
    print(f"Date: {d.get('date')}")
    print(f"Vendor: {d.get('vendor')}")
    print(f"Amount: {d.get('amount')}")
    print(f"Error: {d.get('error_message')}")
    print(f"\nOCR Text (first 200 chars):")
    ocr = d.get('ocr_text', '')
    print(ocr[:200] if ocr else 'None')
