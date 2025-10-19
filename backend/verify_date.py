from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

result = supabase.table('documents').select('*').order('created_at', desc=True).limit(1).execute()
if result.data:
    d = result.data[0]
    print(f"Latest document date: {d.get('date')}")
    print(f"Should be: 2024-09-02")
