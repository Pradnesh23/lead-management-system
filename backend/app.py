from flask import Flask, request, jsonify
import jwt
import datetime
from functools import wraps
from flask_cors import CORS
import sqlite3
import os
import csv
import io

app = Flask(__name__)

# Get environment variables with fallbacks
ALLOWED_ORIGINS = os.getenv('ALLOWED_ORIGINS', 'http://localhost:3000,http://localhost:3001').split(',')
SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key-change-in-production')
PORT = int(os.getenv('PORT', 5000))
DEBUG = os.getenv('FLASK_ENV', 'development') == 'development'

CORS(app, origins=ALLOWED_ORIGINS, 
     allow_headers=["Content-Type", "Authorization"],
     methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
     supports_credentials=True)
app.config['SECRET_KEY'] = SECRET_KEY

# Database setup
def init_db():
    db_path = 'leads.db'
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Create leads table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT,
            status TEXT DEFAULT 'New'
        )
    ''')
    
    # Insert default user if not exists
    cursor.execute('''
        INSERT OR IGNORE INTO users (email, password) 
        VALUES (?, ?)
    ''', ('admin@example.com', 'password123'))
    
    # Insert sample leads if table is empty
    cursor.execute('SELECT COUNT(*) FROM leads')
    if cursor.fetchone()[0] == 0:
        sample_leads = [
            ('John Doe', 'john@example.com', '123-456-7890', 'New'),
            ('Jane Smith', 'jane@example.com', '098-765-4321', 'In Progress'),
            ('Bob Johnson', 'bob@example.com', '555-555-5555', 'Converted')
        ]
        cursor.executemany('''
            INSERT INTO leads (name, email, phone, status) 
            VALUES (?, ?, ?, ?)
        ''', sample_leads)
    
    conn.commit()
    conn.close()
    return db_path

# Initialize database
db_path = init_db()

# Database helper functions
def get_db_connection():
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

# JWT token required decorator
def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = request.headers.get('Authorization')
        
        if not token:
            return jsonify({'message': 'Token is missing!'}), 401
        
        try:
            # Remove 'Bearer ' prefix if present
            if token.startswith('Bearer '):
                token = token[7:]
            
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            # Add user_id to kwargs for use in routes
            kwargs['user_id'] = data['user_id']
        except jwt.ExpiredSignatureError:
            return jsonify({'message': 'Token has expired!'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'message': 'Token is invalid!'}), 401
        
        return f(*args, **kwargs)
    
    return decorated

# Signup endpoint
@app.route('/api/auth/signup', methods=['POST'])
def signup():
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    
    # Validate input
    if not email or not password:
        return jsonify({'message': 'Email and password are required!'}), 400
    
    # Check if user already exists
    conn = get_db_connection()
    existing_user = conn.execute('SELECT * FROM users WHERE email = ?', (email,)).fetchone()
    
    if existing_user:
        conn.close()
        return jsonify({'message': 'User already exists!'}), 409
    
    # Create new user
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO users (email, password) 
        VALUES (?, ?)
    ''', (email, password))
    
    user_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Generate JWT token for new user
    token = jwt.encode({
        'user_id': user_id,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }, app.config['SECRET_KEY'], algorithm='HS256')
    
    return jsonify({'token': token}), 201

# Login endpoint
@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    
    email = data.get('email')
    password = data.get('password')
    
    # Find user in database
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE email = ? AND password = ?', 
                       (email, password)).fetchone()
    conn.close()
    
    if not user:
        return jsonify({'message': 'Invalid credentials!'}), 401
    
    # Generate JWT token
    token = jwt.encode({
        'user_id': user['id'],
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    }, app.config['SECRET_KEY'], algorithm='HS256')
    
    return jsonify({'token': token})

# Get all leads
@app.route('/api/leads', methods=['GET'])
@token_required
def get_leads(user_id):
    conn = get_db_connection()
    leads = conn.execute('SELECT * FROM leads').fetchall()
    conn.close()
    
    # Convert to list of dictionaries
    leads_list = [dict(lead) for lead in leads]
    return jsonify(leads_list)

# Export leads as CSV
@app.route('/api/leads/export', methods=['GET'])
@token_required
def export_leads(user_id):
    conn = get_db_connection()
    leads = conn.execute('SELECT * FROM leads').fetchall()
    conn.close()
    
    # Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)
    
    # Write header
    writer.writerow(['ID', 'Name', 'Email', 'Phone', 'Status'])
    
    # Write data
    for lead in leads:
        writer.writerow([lead['id'], lead['name'], lead['email'], lead['phone'], lead['status']])
    
    # Get CSV string
    csv_data = output.getvalue()
    output.close()
    
    # Return CSV as response
    return csv_data, 200, {
        'Content-Type': 'text/csv',
        'Content-Disposition': 'attachment; filename=leads.csv'
    }

# Create new lead
@app.route('/api/leads', methods=['POST'])
@token_required
def create_lead(user_id):
    data = request.get_json()
    
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    status = data.get('status', 'New')
    
    # Validate required fields
    if not name or not email:
        return jsonify({'message': 'Name and email are required!'}), 400
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Insert new lead
    cursor.execute('''
        INSERT INTO leads (name, email, phone, status) 
        VALUES (?, ?, ?, ?)
    ''', (name, email, phone, status))
    
    lead_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    # Return created lead
    new_lead = {
        'id': lead_id,
        'name': name,
        'email': email,
        'phone': phone,
        'status': status
    }
    
    return jsonify(new_lead), 201

# Update lead
@app.route('/api/leads/<int:lead_id>', methods=['PUT'])
@token_required
def update_lead(user_id, lead_id):
    data = request.get_json()
    
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    status = data.get('status')
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if lead exists
    lead = conn.execute('SELECT * FROM leads WHERE id = ?', (lead_id,)).fetchone()
    
    if not lead:
        conn.close()
        return jsonify({'message': 'Lead not found!'}), 404
    
    # Update lead fields
    cursor.execute('''
        UPDATE leads 
        SET name = COALESCE(?, name), 
            email = COALESCE(?, email), 
            phone = COALESCE(?, phone), 
            status = COALESCE(?, status)
        WHERE id = ?
    ''', (name, email, phone, status, lead_id))
    
    conn.commit()
    conn.close()
    
    # Return updated lead
    updated_lead = {
        'id': lead_id,
        'name': name or lead['name'],
        'email': email or lead['email'],
        'phone': phone or lead['phone'],
        'status': status or lead['status']
    }
    
    return jsonify(updated_lead)

# Delete lead
@app.route('/api/leads/<int:lead_id>', methods=['DELETE'])
@token_required
def delete_lead(user_id, lead_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Check if lead exists
    lead = conn.execute('SELECT * FROM leads WHERE id = ?', (lead_id,)).fetchone()
    
    if not lead:
        conn.close()
        return jsonify({'message': 'Lead not found!'}), 404
    
    # Delete lead
    cursor.execute('DELETE FROM leads WHERE id = ?', (lead_id,))
    conn.commit()
    conn.close()
    
    return jsonify({'message': 'Lead deleted successfully!'})

if __name__ == '__main__':
    app.run(debug=DEBUG, host='0.0.0.0', port=PORT)