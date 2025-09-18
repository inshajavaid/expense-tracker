# Flask Expense Tracker

A modern web application for tracking personal expenses and income, built with Flask and Firebase.

## Features

- 🔐 User authentication with Firebase Auth
- 💰 Track income and expenses
- 📊 Dashboard with financial overview
- 🏷️ Categorize transactions
- 📱 Responsive design
- 🔥 Real-time data with Firebase Firestore

## Setup Instructions

### 1. Prerequisites

- Python 3.7 or higher
- Firebase project with Authentication and Firestore enabled

### 2. Firebase Setup

1. Go to [Firebase Console](https://console.firebase.google.com/)
2. Create a new project or use an existing one
3. Enable Authentication (Email/Password)
4. Enable Firestore Database
5. Go to Project Settings > Service Accounts
6. Generate a new private key and download the JSON file
7. **Important**: Copy the example file and add your credentials:
   ```bash
   cp firebase-service-account.example.json firebase-service-account.json
   ```
   Then edit `firebase-service-account.json` with your actual Firebase credentials.

### 3. Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up Firebase configuration:
   ```bash
   python setup_firebase.py
   ```
   This will help you configure Firebase and create the necessary files.

4. (Alternative) Manual setup:
   - Copy `firebase-service-account.example.json` to `firebase-service-account.json`
   - Edit `firebase-service-account.json` with your actual Firebase credentials
   - Create a `.env` file with your configuration:
     ```
     SECRET_KEY=your-secret-key-here
     FIREBASE_PROJECT_ID=your-firebase-project-id
     ```

### 4. Running the Application

**Easy way:**
```bash
python run.py
```

**Direct way:**
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

1. **Register**: Create a new account with your email and password
2. **Login**: Sign in to access your dashboard
3. **Add Transactions**: Use the form to add income or expenses
4. **View Dashboard**: See your financial overview and recent transactions
5. **Manage**: Delete transactions as needed

## Project Structure

```
expense_tracker/
├── app.py                              # Main Flask application
├── requirements.txt                    # Python dependencies
├── firebase-service-account.json       # Firebase service account key (not in git)
├── firebase-service-account.example.json # Example Firebase config
├── .env                               # Environment variables (not in git)
├── .gitignore                         # Git ignore rules
├── templates/                         # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   └── dashboard.html
└── static/
    └── css/
        └── style.css                  # Custom styles
```

## Security Notes

- **Never commit your `firebase-service-account.json` file to version control**
- The `.gitignore` file is configured to exclude sensitive files
- Use a strong secret key in your `.env` file
- Keep your Firebase project settings secure
- Always use the example file as a template for your actual credentials

## Technologies Used

- **Backend**: Flask, Firebase Admin SDK
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Database**: Firebase Firestore
- **Authentication**: Firebase Auth
- **Icons**: Font Awesome

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.
