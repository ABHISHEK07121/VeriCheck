# VeriCheck - Content Verification Platform

A full-stack web application for verifying the authenticity and safety of online content, including job postings and URLs.

## Project Structure

```
VeriCheck-main/
├── client/         # React frontend
│   ├── src/
│   ├── public/
│   └── package.json
├── server/         # Flask backend
│   ├── app.py
│   ├── requirements.txt
│   └── vericheck.db
└── .vscode/       # VS Code configuration
```

## Prerequisites

Before running this project, ensure you have:

- **Python 3.8+** installed
- **Node.js 14+** and npm installed
- **Visual Studio Code** (recommended)

## Setup Instructions

### 1. Open in Visual Studio Code

1. Open VS Code
2. Go to `File > Open Folder`
3. Select the `VeriCheck-main` folder
4. VS Code will recommend installing extensions - click **Install All** when prompted

### 2. Set Up Python Backend

#### Option A: Using VS Code Terminal
```powershell
# Navigate to server folder
cd server

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Option B: Using VS Code Tasks
1. Press `Ctrl+Shift+P`
2. Type "Tasks: Run Task"
3. Select "Install Python Dependencies"

### 3. Set Up React Frontend

#### Option A: Using VS Code Terminal
```powershell
# Navigate to client folder
cd client

# Install dependencies
npm install
```

#### Option B: Using VS Code Tasks
1. Press `Ctrl+Shift+P`
2. Type "Tasks: Run Task"
3. Select "Install NPM Dependencies"

## Running the Application

### Method 1: Using VS Code Tasks (Recommended)

1. Press `Ctrl+Shift+P`
2. Type "Tasks: Run Task"
3. Select "Run Both Backend and Frontend"

This will start both servers in separate terminals:
- **Backend**: http://localhost:5000
- **Frontend**: http://localhost:3000

### Method 2: Manual Start

**Terminal 1 - Backend:**
```powershell
cd server
.\venv\Scripts\activate
python app.py
```

**Terminal 2 - Frontend:**
```powershell
cd client
npm start
```

### Method 3: Using Debug Configuration

1. Go to Run and Debug panel (`Ctrl+Shift+D`)
2. Select "Full Stack: Backend + Frontend" from dropdown
3. Click the green play button

## Development Workflow

### Backend Development
- Main file: `server/app.py`
- Database: `server/vericheck.db` (SQLite)
- To debug: Use "Python: Flask Backend" launch configuration

### Frontend Development
- Main files: `client/src/`
- To debug: Use "Chrome: React Frontend" launch configuration
- Changes auto-reload in browser

## Useful VS Code Commands

- **Run Tasks**: `Ctrl+Shift+P` → "Tasks: Run Task"
- **Start Debugging**: `F5`
- **Stop Debugging**: `Shift+F5`
- **Toggle Terminal**: `` Ctrl+` ``
- **Command Palette**: `Ctrl+Shift+P`

## Testing

Run backend tests:
```powershell
cd server
.\venv\Scripts\activate
python test_vericheck.py
```

Run frontend tests:
```powershell
cd client
npm test
```

## Troubleshooting

### Backend Issues
- **Port 5000 already in use**: Stop other Flask apps or change port in `app.py`
- **Module not found**: Ensure virtual environment is activated and dependencies installed
- **Database locked**: Close any other processes accessing `vericheck.db`

### Frontend Issues
- **Port 3000 already in use**: Stop other React apps or set `PORT=3001` in terminal
- **npm install fails**: Try deleting `node_modules` and `package-lock.json`, then run `npm install` again
- **Blank page**: Check browser console for errors, ensure backend is running

### Python Virtual Environment
If virtual environment activation fails:
```powershell
# Allow script execution (run PowerShell as Administrator)
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Features

- User authentication and authorization
- URL safety verification
- Job posting authenticity check
- Content risk analysis
- Audit logs and history
- Dashboard analytics

## API Endpoints

- `POST /api/register` - User registration
- `POST /api/login` - User login
- `POST /api/analyze` - Analyze content
- `GET /api/history` - Get user scan history
- `GET /api/audit-logs` - Get audit logs (admin)

## Tech Stack

**Backend:**
- Flask (Python web framework)
- SQLite (Database)
- TextBlob (NLP analysis)
- Flask-CORS (Cross-origin support)

**Frontend:**
- React 19
- React Router (Routing)
- Axios (HTTP client)
- Framer Motion (Animations)
- Recharts (Charts)
- Lucide React (Icons)

## Contributing

1. Create a new branch for your feature
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

This project is for educational purposes.
