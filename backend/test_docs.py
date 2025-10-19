from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

result = supabase.table('documents').select('*').order('created_at', desc=True).limit(3).execute()
print('Last 3 documents:')
for d in result.data:
    print(f"ID: {d['id']}")
    print(f"Date: {d.get('date')}")
    print(f"Amount: {d.get('amount')}")
    print(f"Vendor: {d.get('vendor')}")
    print(f"Status: {d.get('status')}")
    print('---')
