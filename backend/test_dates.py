from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

result = supabase.table('transactions').select('*').limit(5).execute()
print('First 5 transactions:')
for t in result.data:
    print(f"Date: {t['date']}, Description: {t['description']}, Amount: {t['amount']}")
