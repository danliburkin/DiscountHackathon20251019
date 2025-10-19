from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()
supabase = create_client(os.getenv('SUPABASE_URL'), os.getenv('SUPABASE_KEY'))

# Delete the incorrectly dated document
result = supabase.table('documents').delete().eq('id', '16018396-cd2d-46a0-91e0-168d41b87870').execute()
print('Deleted document:', result.data)
