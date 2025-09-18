#!/usr/bin/env python3
"""
Firebase Setup Helper Script
This script helps you set up Firebase for the Expense Tracker application.
"""

import os
import json
from pathlib import Path

def check_firebase_setup():
    """Check if Firebase is properly configured."""
    print("🔍 Checking Firebase setup...")
    
    # Check for service account file
    service_account_file = Path("firebase-service-account.json")
    if not service_account_file.exists():
        print("❌ Firebase service account file not found!")
        print("   Please download your service account key from Firebase Console")
        print("   and save it as 'firebase-service-account.json' in the project root.")
        return False
    
    # Check if file is valid JSON
    try:
        with open(service_account_file, 'r') as f:
            service_account = json.load(f)
        
        if 'project_id' not in service_account:
            print("❌ Invalid service account file format!")
            return False
        
        print(f"✅ Firebase service account found for project: {service_account['project_id']}")
        return True
        
    except json.JSONDecodeError:
        print("❌ Service account file is not valid JSON!")
        return False

def create_env_file():
    """Create .env file if it doesn't exist."""
    env_file = Path(".env")
    
    if not env_file.exists():
        print("📝 Creating .env file...")
        
        # Try to get project ID from service account
        try:
            with open("firebase-service-account.json", 'r') as f:
                service_account = json.load(f)
            project_id = service_account.get('project_id', 'your-firebase-project-id')
        except:
            project_id = 'your-firebase-project-id'
        
        env_content = f"""SECRET_KEY=your-secret-key-change-in-production
FIREBASE_PROJECT_ID={project_id}
"""
        
        with open(env_file, 'w') as f:
            f.write(env_content)
        
        print("✅ .env file created!")
        print("   Please update the SECRET_KEY with a secure random string.")
    else:
        print("✅ .env file already exists!")

def main():
    """Main setup function."""
    print("🚀 Firebase Setup Helper for Expense Tracker")
    print("=" * 50)
    
    # Check Firebase setup
    firebase_ok = check_firebase_setup()
    
    # Create .env file
    create_env_file()
    
    print("\n📋 Next Steps:")
    print("1. Make sure you have enabled Authentication and Firestore in Firebase Console")
    print("2. Install dependencies: pip install -r requirements.txt")
    print("3. Run the application: python app.py")
    
    if not firebase_ok:
        print("\n⚠️  Firebase setup incomplete. Please complete the setup before running the app.")
    else:
        print("\n✅ Setup complete! You can now run the application.")

if __name__ == "__main__":
    main()
