"""
Interactive script to create .env file with Supabase credentials.
Run this before starting the backend server.
"""
import os

def create_env_file():
    """
    Interactive setup to create .env file.
    """
    print("=" * 60)
    print("Recon-AI Backend - Environment Configuration")
    print("=" * 60)
    print()
    
    # Check if .env already exists
    if os.path.exists('.env'):
        response = input(".env file already exists. Overwrite? (y/n): ").lower()
        if response != 'y':
            print("Setup cancelled.")
            return
    
    print("Please provide your Supabase credentials:")
    print("(Get these from https://app.supabase.com → Settings → API)")
    print()
    
    # Get Supabase URL
    supabase_url = input("Supabase Project URL: ").strip()
    if not supabase_url:
        print("Error: Supabase URL is required")
        return
    
    # Get Supabase Key
    supabase_key = input("Supabase Anon/Public Key: ").strip()
    if not supabase_key:
        print("Error: Supabase Key is required")
        return
    
    # Get CORS origins (optional)
    print()
    print("CORS Settings (press Enter for default: http://localhost:5173)")
    allowed_origins = input("Allowed Origins (comma-separated): ").strip()
    if not allowed_origins:
        allowed_origins = "http://localhost:5173,http://localhost:3000"
    
    # Get port (optional)
    port = input("Server Port (default: 8000): ").strip()
    if not port:
        port = "8000"
    
    # Create .env content
    env_content = f"""# Supabase Configuration
SUPABASE_URL={supabase_url}
SUPABASE_KEY={supabase_key}

# CORS Settings
ALLOWED_ORIGINS={allowed_origins}

# Server Configuration
PORT={port}
"""
    
    # Write to .env file
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        
        print()
        print("✓ .env file created successfully!")
        print()
        print("Next steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Start server: uvicorn main:app --reload")
        print()
        
    except Exception as e:
        print(f"Error creating .env file: {e}")


if __name__ == "__main__":
    create_env_file()

