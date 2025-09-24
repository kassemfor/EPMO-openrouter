# EPMO PMO Dashboard Applications

Two comprehensive Project Management Office (PMO) dashboard applications for enterprise project management.

## 🚀 Applications

### 1. EPMO Gantt (React/Vite) - ✅ FULLY WORKING
A modern React application with interactive Gantt charts for project scheduling and management.

**Features:**
- Interactive Gantt chart visualization
- Supabase backend integration
- Project task management
- Responsive design
- Real-time project tracking

**Status:** ✅ Fully functional and ready to use

### 2. PMO Dash App (Python/Dash) - ⚠️ SETUP COMPLETE
A Python-based dashboard using Dash/Plotly for comprehensive PMO analytics.

**Features:**
- SQLite database with seeded project data
- Multiple dashboard pages (Projects, Schedule, Reports, etc.)
- Plotly visualizations
- Ready for PostgreSQL migration

**Status:** ⚠️ Dependencies installed, needs import structure fixes

## 🛠️ Quick Start

### React App (EPMO Gantt)
```bash
cd epmo-gantt
npm install
npm run dev
# Open http://localhost:5173
```

### Python App (PMO Dash)
```bash
cd pmo-dash-app/pmo-dash-app
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

pip install -r requirements.txt
python -m pmo_dash.app
# Open http://127.0.0.1:8050
```

## 📁 Project Structure

```
├── epmo-gantt/              # React/Vite Gantt Chart App
│   ├── src/
│   │   ├── pages/
│   │   ├── services/
│   │   └── components/
│   ├── package.json
│   └── README.md
│
├── pmo-dash-app/           # Python Dash Analytics App
│   ├── pmo-dash-app/
│   │   └── pmo_dash/
│   │       ├── pages/
│   │       ├── services/
│   │       └── assets/
│   └── requirements.txt
│
└── README.md               # This file
```

## 🔧 Installation Requirements

### System Requirements
- **Node.js:** v18+ and npm
- **Python:** 3.10+
- **Git:** For version control

### React App Dependencies
- React 18.2.0
- Vite 5.4.7
- React Router DOM 6.26.1
- Supabase JS 2.45.0
- Gantt Task React 0.3.9

### Python App Dependencies
- Dash 2.17.1
- Plotly 5.23.0
- SQLAlchemy 2.0.32
- SQLModel 0.0.16
- Pydantic 2.9.2

## 🌐 Environment Setup

### React App (.env)
```env
VITE_SUPABASE_URL=https://YOUR-PROJECT.supabase.co
VITE_SUPABASE_ANON_KEY=YOUR-ANON-KEY
```

### Python App (.env)
```env
DATABASE_URL=sqlite:///./pmo.db
HOST=127.0.0.1
PORT=8050
DEBUG=true
```

## 🚀 Deployment

### React App
- Build: `npm run build`
- Preview: `npm run preview`
- Deploy to Vercel, Netlify, or any static host

### Python App
- Supports SQLite (development) and PostgreSQL (production)
- Deploy to Heroku, AWS, or any Python hosting service

## 🐛 Known Issues

### Python App Import Issues
The Python app has relative import structure issues that need fixing:
- `ImportError: attempted relative import beyond top-level package`
- Solution: Refactor import paths in the package structure

### React App Notes
- Requires Supabase configuration for full functionality
- Falls back to sample data if no tasks found
- Supports both authenticated and anonymous access

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test both applications
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 📧 Contact

For questions or support, please contact: kris.kemp00@gmail.com

---

**Last Updated:** September 2025
**Version:** 1.0.0
**Status:** React App Production Ready | Python App Development Phase
