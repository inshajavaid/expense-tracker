import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    FIREBASE_PROJECT_ID = os.getenv('FIREBASE_PROJECT_ID')
    
    # Firebase configuration
    FIREBASE_SERVICE_ACCOUNT_PATH = 'firebase-service-account.json'
    
    # Application settings
    DEBUG = True
    HOST = '0.0.0.0'
    PORT = 5000
