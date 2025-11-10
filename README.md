# Lead Management System

A full-stack lead management application with authentication, built with Next.js (Frontend) and Flask (Backend).

## Features

- User authentication with JWT (login/signup)
- View leads in a table format
- Add new leads
- Edit existing leads
- Delete leads
- Export leads as CSV
- Responsive UI with Tailwind CSS
- Persistent data storage with SQLite

## Prerequisites

- Node.js (v14 or higher)
- Python (v3.7 or higher)
- pip (Python package installer)

## Setup Instructions

### Backend (Flask)

1. Navigate to the backend directory:
   ```
   cd backend
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

5. Run the Flask server:
   ```
   python app.py
   ```

   The backend will be running on http://localhost:5000
   Note: On first run, the application will create a SQLite database (leads.db) with sample data

### Frontend (Next.js)

1. Navigate to the frontend directory:
   ```
   cd frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Run the development server:
   ```
   npm run dev
   ```

   The frontend will be running on http://localhost:3000

## Usage

1. Start both the backend and frontend servers as described above
2. Open your browser and go to http://localhost:3000
3. You can either:
   - **Sign in** with existing credentials:
     - Email: admin@example.com
     - Password: password123
   - **Sign up** with a new account at http://localhost:3000/signup
4. You'll be redirected to the leads dashboard where you can:
   - View leads in a table
   - Add new leads
   - Edit existing leads
   - Delete leads
   - Export all leads as CSV

## Deployment to GitHub

To deploy this project to your GitHub account:

1. Create a new repository on GitHub (e.g., `lead-management-system`)
2. Add the remote origin:
   ```
   git remote add origin https://github.com/Pradnesh23/lead-management-system.git
   ```
3. Push the code:
   ```
   git push -u origin master
   ```

## Development Notes

- The backend uses a virtual environment to isolate dependencies
- The frontend uses TypeScript with proper type declarations
- Authentication is handled via JWT tokens stored in localStorage
- CORS is configured to allow requests from localhost:3000 and localhost:3001
- Data is persisted in a SQLite database (leads.db) created automatically on first run

## API Endpoints

### Authentication
- POST `/api/auth/signup` - Create a new user account and return JWT token
- POST `/api/auth/login` - Authenticate user and return JWT token

### Leads
- GET `/api/leads` - Get all leads (requires authentication)
- POST `/api/leads` - Create a new lead (requires authentication)
- PUT `/api/leads/:id` - Update a lead (requires authentication)
- DELETE `/api/leads/:id` - Delete a lead (requires authentication)
- GET `/api/leads/export` - Export all leads as CSV (requires authentication)

## Technologies Used

- **Frontend**: Next.js, TypeScript, Tailwind CSS, Axios
- **Backend**: Flask, PyJWT, SQLite3
- **Authentication**: JWT (JSON Web Tokens)
- **Database**: SQLite