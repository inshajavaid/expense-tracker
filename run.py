#!/usr/bin/env python3
"""
Development server runner for Expense Tracker
"""

import os
import sys
from pathlib import Path

def check_requirements():
    """Check if all requirements are installed."""
    try:
        import flask
        import firebase_admin
        print("✅ All required packages are installed!")
        return True
    except ImportError as e:
        print(f"❌ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_firebase_config():
    """Check Firebase configuration."""
    if not Path("firebase-service-account.json").exists():
        print("⚠️  Firebase service account file not found!")
        print("   Run: python setup_firebase.py")
        return False
    
    if not Path(".env").exists():
        print("⚠️  .env file not found!")
        print("   Run: python setup_firebase.py")
        return False
    
    print("✅ Firebase configuration found!")
    return True

def main():
    """Main function to run the development server."""
    print("🚀 Starting Expense Tracker Development Server")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Check Firebase config
    if not check_firebase_config():
        print("\n💡 Tip: Run 'python setup_firebase.py' to set up Firebase")
        response = input("Continue anyway? (y/N): ").lower()
        if response != 'y':
            sys.exit(1)
    
    # Import and run the app
    try:
        from app import app
        print("\n🌐 Starting Flask development server...")
        print("   Open your browser to: http://localhost:5000")
        print("   Press Ctrl+C to stop the server")
        print("-" * 50)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
