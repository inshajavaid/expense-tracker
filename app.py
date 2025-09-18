from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
import firebase_admin
from firebase_admin import credentials, firestore, auth
import os
from datetime import datetime
import json
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Firebase Admin SDK
if not firebase_admin._apps:
    try:
        cred = credentials.Certificate(Config.FIREBASE_SERVICE_ACCOUNT_PATH)
        firebase_admin.initialize_app(cred)
    except FileNotFoundError:
        print("Warning: Firebase service account file not found. Please add 'firebase-service-account.json' to the project root.")
        print("You can download this file from Firebase Console > Project Settings > Service Accounts")

db = firestore.client() if firebase_admin._apps else None

# Routes
@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    print("Login route accessed")
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        print(f"Attempting login for email: {email}")
        
        if not db:
            print("Firebase not configured")
            flash('Firebase not configured. Please check your setup.', 'error')
            return render_template('login.html')
        
        try:
            # Check if user exists in Firestore
            users_ref = db.collection('users').where('email', '==', email)
            users = list(users_ref.stream())
            print(f"Found {len(users)} users with email {email}")
            
            user_found = False
            for user_doc in users:
                user_data = user_doc.to_dict()
                print(f"Checking password for user: {user_data.get('email')}")
                if user_data.get('password') == password:  # In production, use proper password hashing
                    session['user'] = {
                        'uid': user_doc.id,
                        'email': user_data['email'],
                        'display_name': user_data.get('display_name', '')
                    }
                    user_found = True
                    print("Login successful!")
                    break
                else:
                    print("Password mismatch")
            
            if user_found:
                flash('Login successful!', 'success')
                return redirect(url_for('dashboard'))
            else:
                print("No matching user found")
                flash('Invalid credentials. Please try again.', 'error')
                
        except Exception as e:
            print(f"Login error: {str(e)}")
            flash(f'Login failed: {str(e)}', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    print("Register route accessed")
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        display_name = request.form['display_name']
        print(f"Attempting registration for email: {email}")
        
        if not db:
            print("Firebase not configured")
            flash('Firebase not configured. Please check your setup.', 'error')
            return render_template('register.html')
        
        try:
            # Check if user already exists
            users_ref = db.collection('users').where('email', '==', email)
            existing_users = list(users_ref.stream())
            print(f"Found {len(existing_users)} existing users with email {email}")
            
            if existing_users:
                flash('Email already registered. Please use a different email.', 'error')
                return render_template('register.html')
            
            # Create user in Firestore
            user_data = {
                'email': email,
                'password': password,  # In production, use proper password hashing
                'display_name': display_name,
                'created_at': datetime.now()
            }
            
            print(f"Creating user with data: {user_data}")
            user_ref = db.collection('users').add(user_data)
            user_id = user_ref[1].id
            print(f"User created with ID: {user_id}")
            
            session['user'] = {
                'uid': user_id,
                'email': email,
                'display_name': display_name
            }
            flash('Registration successful!', 'success')
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            print(f"Registration error: {str(e)}")
            flash(f'Registration failed: {str(e)}', 'error')
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('login'))

@app.route('/test-firebase')
def test_firebase():
    """Test route to check Firebase connection"""
    if not db:
        return jsonify({'status': 'error', 'message': 'Firebase not configured'})
    
    try:
        # Test Firestore connection
        test_ref = db.collection('test').document('connection')
        test_ref.set({'timestamp': datetime.now(), 'status': 'connected'})
        
        # Get all users to see what's in the database
        users_ref = db.collection('users')
        users = list(users_ref.stream())
        
        user_list = []
        for user in users:
            user_data = user.to_dict()
            user_data['id'] = user.id
            # Don't include password in response for security
            if 'password' in user_data:
                del user_data['password']
            user_list.append(user_data)
        
        return jsonify({
            'status': 'success', 
            'message': 'Firebase connected successfully',
            'users_count': len(user_list),
            'users': user_list
        })
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if not db:
        flash('Firebase not configured. Please check your setup.', 'error')
        return redirect(url_for('login'))
    
    user_id = session['user']['uid']
    
    try:
        # Get user's expenses
        expenses_ref = db.collection('expenses').where('user_id', '==', user_id)
        expenses = expenses_ref.stream()
        
        expense_list = []
        total_income = 0
        total_expenses = 0
        
        for expense in expenses:
            expense_data = expense.to_dict()
            expense_data['id'] = expense.id
            expense_list.append(expense_data)
            
            if expense_data['type'] == 'income':
                total_income += expense_data['amount']
            else:
                total_expenses += expense_data['amount']
        
        balance = total_income - total_expenses
        
        return render_template('dashboard.html', 
                             expenses=expense_list,
                             total_income=total_income,
                             total_expenses=total_expenses,
                             balance=balance)
    except Exception as e:
        flash('Error loading dashboard. Please try again.', 'error')
        return render_template('dashboard.html', 
                             expenses=[],
                             total_income=0,
                             total_expenses=0,
                             balance=0)

@app.route('/add_expense', methods=['POST'])
def add_expense():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if not db:
        flash('Firebase not configured. Please check your setup.', 'error')
        return redirect(url_for('dashboard'))
    
    try:
        user_id = session['user']['uid']
        amount = float(request.form['amount'])
        description = request.form['description']
        category = request.form['category']
        expense_type = request.form['type']
        
        expense_data = {
            'user_id': user_id,
            'amount': amount,
            'description': description,
            'category': category,
            'type': expense_type,
            'date': datetime.now()
        }
        
        db.collection('expenses').add(expense_data)
        flash('Transaction added successfully!', 'success')
    except ValueError:
        flash('Invalid amount. Please enter a valid number.', 'error')
    except Exception as e:
        flash('Error adding transaction. Please try again.', 'error')
    
    return redirect(url_for('dashboard'))

@app.route('/delete_expense/<expense_id>')
def delete_expense(expense_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    
    if not db:
        flash('Firebase not configured. Please check your setup.', 'error')
        return redirect(url_for('dashboard'))
    
    try:
        # Verify the expense belongs to the current user
        expense_ref = db.collection('expenses').document(expense_id)
        expense = expense_ref.get()
        
        if expense.exists and expense.to_dict()['user_id'] == session['user']['uid']:
            expense_ref.delete()
            flash('Transaction deleted successfully!', 'success')
        else:
            flash('Transaction not found or unauthorized.', 'error')
    except Exception as e:
        flash('Error deleting transaction. Please try again.', 'error')
    
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True)
