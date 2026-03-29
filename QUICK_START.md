# 🚚 Integrated Frontend + Backend on Same Port

## ✨ What's New

Now you can run **everything on ONE port (5000)** with **ONE command**!

- ✅ Frontend serves from Flask backend
- ✅ Only 1 terminal needed
- ✅ Only 1 port (5000)
- ✅ One command to start everything

---

## 🚀 How to Run

### Step 1: Install Dependencies (First Time Only)

```bash
cd c:\Users\sanmu\Downloads\files (1)
pip install flask flask-cors
```

### Step 2: Start Backend (Frontend Runs Automatically!)

```bash
python app.py
```

**You should see:**

```
======================================================================
  🚚 Logistics Delivery Optimizer - INTEGRATED BACKEND + FRONTEND
======================================================================

  Dashboard: http://localhost:5000

  API Endpoints:
    GET  /                        - Frontend Dashboard
    POST /api/upload-csv          - Upload CSV file for optimization
    POST /api/optimize            - Optimize from JSON deliveries list
    GET  /api/sample              - Load and optimize sample dataset
    GET  /api/health              - Health check

  ✅ Everything runs on ONE PORT: 5000
  ✅ Both backend API and frontend available
======================================================================
```

### Step 3: Open Browser

Go to: **`http://localhost:5000`**

**That's it! Both frontend and backend are running! 🎉**

---

## 📊 Usage

1. **Frontend Dashboard** loads at `http://localhost:5000`
2. **Upload CSV** or click "Load Sample Dataset"
3. **View Results** - All analysis happens in the browser
4. **Download** - Export as CSV or JSON

---

## 🧪 Test Backend API

```bash
# Test health check
curl http://localhost:5000/api/health

# Test sample data
curl http://localhost:5000/api/sample

# Upload CSV
curl -X POST -F "file=@sample_deliveries.csv" http://localhost:5000/api/upload-csv
```

---

## 📁 Project Structure

```
files (1)/
├── app.py                    # Backend API (serves frontend too!)
├── algorithm.py              # Core algorithm
├── static/
│   └── index.html           # Frontend dashboard
├── sample_deliveries.csv    # Test data
└── QUICK_START.md          # This file
```

---

## ✅ Old Way vs New Way

### Old Way (2 Terminals, 2 Ports)
```bash
# Terminal 1: Backend on port 5000
python app.py

# Terminal 2: Frontend on port 8000
python -m http.server 8000

# Browser: http://localhost:8000
```

### New Way (1 Terminal, 1 Port) ⭐
```bash
# Terminal 1: Everything on port 5000
python app.py

# Browser: http://localhost:5000
```

---

**That's all! One command, everything runs! 🚀**
