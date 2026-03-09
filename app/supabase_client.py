import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

url: str = os.getenv("SUPABASE_URL", "")
# 優先使用 Service Role Key (後端操作建議)，若無則嘗試使用 Anon Key
key: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY") or os.getenv("SUPABASE_ANON_KEY", "")

try:
    if not url or not url.startswith("http"):
        raise ValueError("Invalid or missing SUPABASE_URL")
    if not key:
        raise ValueError("Missing Supabase Key (both Service Role and Anon are empty)")
    
    supabase: Client = create_client(url, key)
except Exception as e:
    print(f"Warning: Supabase client could not be initialized: {e}")
    supabase = None

def get_supabase():
    return supabase
