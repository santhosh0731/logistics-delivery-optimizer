# 🚚 Logistics Delivery Optimizer

**Full-Stack Web Application** — Upload delivery datasets and get optimized assignments using a Min-Heap Greedy Algorithm. **Backend and Frontend integrated on a single port!**

---

## 🎯 What It Does

1. **Upload CSV** - Your delivery data with one command
2. **Backend Analysis** - Server processes with min-heap algorithm  
3. **View Results** - Real-time dashboard with live metrics
4. **Export Data** - Download optimized assignments as CSV or JSON

---

## 🚀 Quick Start (One Command!)

### Step 1: Install Dependencies (First Time Only)

```bash
cd c:\Users\sanmu\Downloads\files (1)
pip install flask flask-cors
```

### Step 2: Start Everything

```bash
python app.py
```

**✅ You should see:**

```
======================================================================
  🚚 Logistics Delivery Optimizer - INTEGRATED BACKEND + FRONTEND
======================================================================

  Dashboard: http://localhost:5000

  API Endpoints:
    GET  /                        - Frontend Dashboard
    POST /api/upload-csv          - Upload CSV file for optimization
    POST /api/sample              - Load and optimize sample dataset
    GET  /api/health              - Health check

  ✅ Everything runs on ONE PORT: 5000
  ✅ Both backend API and frontend available
======================================================================
```

### Step 3: Open Dashboard

Open your browser and go to:

```
http://localhost:5000
```

**That's it! Both frontend and backend are running! 🎉**

---

## 📋 Data Format

### Required CSV Columns

```csv
location_id,distance,priority
L-01,12,High
L-02,8,High
L-03,7,Medium
L-04,3,Low
```

| Column | Type | Notes |
|--------|------|-------|
| `location_id` | string | Unique ID |
| `distance` | number | Distance in km |
| `priority` | enum | High / Medium / Low |

### Flexible Column Names

The system recognizes these aliases:
- **location_id**: `location`, `loc`, `id`, `loc_id`
- **distance**: `dist`, `km`, `distance_km`
- **priority**: `pri`, `urgency`, `level`

---

## 📊 Dashboard Features

### Upload & Preview
- 📂 **Drag-and-drop** or click-to-browse CSV files
- 👁️ **Data preview** table showing all rows
- ⚡ **Load sample dataset** button for quick demo

### Live Controls
- **▶ Run Step** - Execute one assignment manually
- **⟳ Auto-Run** - Animate algorithm step-by-step (adjustable speed)
- **⏩ Run All** - Instant complete optimization
- **↑ New File** - Upload a different dataset
- **↺ Reset** - Start algorithm over

### Live Metrics (5 Cards)
- **Assigned** - Deliveries processed / total
- **High Priority** - Urgent deliveries assigned
- **Total km** - Sum of all agent distances
- **Imbalance** - Max difference between agents
- **Step** - Current step / total steps

### Results Display
- 📋 **Sorted Queue** - Priority-ordered deliveries with heap visualization
- 🏃 **Agent Workload** - Per-agent assignments, totals, and delivery lists
- 📊 **Distance Comparison** - Bar chart showing workload distribution
- 📥 **Assignment Log** - Real-time log of each assignment decision
- 🔬 **Algorithm State** - Min-heap state and statistics
- 📑 **Final Assignment Table** - Complete results table
- ⬇️ **Download Buttons** - Export as CSV or JSON

---

## 🔄 API Endpoints

### Upload and Optimize CSV File
```bash
curl -X POST -F "file=@deliveries.csv" http://localhost:5000/api/upload-csv
```

**Parameters:**
- `file` (multipart/form-data) - CSV file
- `num_agents` (optional, default: 3) - Number of agents

**Response:**
```json
{
  "file_name": "deliveries.csv",
  "rows_parsed": 15,
  "rows_processed": 15,
  "deliveries": [...],
  "agents": [
    {
      "agent": "Agent A",
      "total_distance_km": 42.5,
      "num_deliveries": 5,
      "deliveries": [...]
    }
  ],
  "statistics": {
    "total_km": 127.5,
    "max_km": 45.0,
    "min_km": 40.0,
    "imbalance_km": 5.0
  }
}
```

### Optimize from JSON
```bash
curl -X POST http://localhost:5000/api/optimize \
  -H "Content-Type: application/json" \
  -d '{"deliveries": [...], "num_agents": 3}'
```

### Get Sample Dataset and Results
```bash
curl http://localhost:5000/api/sample
```

### Health Check
```bash
curl http://localhost:5000/api/health
```

---

## 🔬 Algorithm Details

### Min-Heap Greedy Assignment

**Phase 1 — Sort O(n log n):**
1. Sort by priority (High → Medium → Low)
2. Then by distance (ascending)

**Phase 2 — Assignment O(n log k):**
1. Maintain min-heap of agents (sorted by current workload)
2. For each delivery: assign to agent with minimum total distance
3. Update agent's total and rebalance heap

**Total Complexity:** **O(n log n + n log k)** ≈ **O(n log n)**
- n = number of deliveries
- k = number of agents (typically 3)

**Example Assignment:**
```
Initial: Agents A, B, C all at 0 km

Step 1: L-01 (High, 12 km) → Agent A (0 + 12 = 12 km)
Step 2: L-02 (High, 8 km)  → Agent B (0 + 8 = 8 km)   [min heap]
Step 3: L-03 (High, 22 km) → Agent C (0 + 22 = 22 km)
Step 4: L-04 (High, 5 km)  → Agent B (8 + 5 = 13 km)  [min heap]
...
Result: Balanced workload across all agents
```

---

## 📁 Project Structure

```
logistics-delivery-optimizer/
├── app.py                          # Flask backend API + frontend server
├── algorithm.py                    # Core min-heap greedy algorithm
├── static/
│   └── index.html                  # Frontend dashboard (served by Flask)
├── sample_deliveries.csv             # Test data (15 sample deliveries)
├── QUICK_START.md                   # Quick reference guide
├── INTEGRATION_SUMMARY.txt          # Integration notes
└── README.md                        # This file
```

---

## 🧪 Testing the API

### Test 1: Health Check
```bash
curl http://localhost:5000/api/health
```

**Output:**
```json
{
  "status": "ok",
  "service": "Logistics Optimizer API",
  "version": "1.0"
}
```

### Test 2: Load Sample Dataset
```bash
curl http://localhost:5000/api/sample
```

### Test 3: Upload Your CSV
```bash
curl -X POST -F "file=@sample_deliveries.csv" http://localhost:5000/api/upload-csv
```

---

## 🛠️ Requirements

- **Python 3.7+**
- **Flask** - Web framework for API
- **Flask-CORS** - Cross-origin request handling

**Install:**
```bash
pip install flask flask-cors
```

---

## ❓ FAQ & Troubleshooting

### Q: Port 5000 already in use?
```bash
# Check what's using port 5000
netstat -ano | findstr :5000

# Kill the process (Windows)
taskkill /PID <PID> /F
```

### Q: "No file uploaded" error
- Ensure CSV has header row
- Required columns: `location_id`, `distance`, `priority`
- All distances must be numeric

### Q: "Connection refused" error
- Make sure `python app.py` is running
- Check you're using `http://localhost:5000` (not 5000 in URL)

### Q: How do I increase the number of agents?
In the frontend, modify the upload form or use the API:
```bash
curl -X POST -F "file=@deliveries.csv" -F "num_agents=5" http://localhost:5000/api/upload-csv
```

### Q: Can I use Excel files?
Currently CSV is supported. Convert Excel to CSV first, or modify the code to handle `.xlsx` files.

---

## 💡 Usage Tips

- **Start with sample data** - Click "Load Sample Dataset" to understand the workflow
- **CSV format** - Best compatibility and performance
- **Check imbalance metric** - Lower is better (more balanced workload)
- **Export results** - Use CSV for further analysis or JSON for API integration
- **Large datasets** - Use "Run All" for instant results instead of step-by-step animation

---

## 📊 Sample Output

**CSV Export:**
```csv
Agent,Location ID,Distance (km),Priority
Agent A,L-01,12,High
Agent B,L-02,8,High
Agent C,L-03,22,High
Agent B,L-04,5,High
...
```

**JSON Export:**
```json
{
  "file": "sample_deliveries.csv",
  "total_deliveries": 15,
  "num_agents": 3,
  "agents": [
    {
      "agent": "Agent A",
      "total_distance_km": 42.5,
      "num_deliveries": 5,
      "deliveries": [...]
    }
  ],
  "statistics": {
    "total_km": 127.5,
    "max_km": 45.0,
    "min_km": 40.0,
    "imbalance_km": 5.0
  }
}
```

---

## 🔑 Key Features

✅ **Integrated Frontend + Backend** - Single port, single command
✅ **Min-Heap Algorithm** - Optimal O(n log n) complexity
✅ **Priority-Based** - High priority deliveries assigned first
✅ **Load Balancing** - Minimizes workload imbalance
✅ **Real-time Visualization** - Watch assignment happen live
✅ **Multiple Export Formats** - CSV and JSON
✅ **Flexible Input** - CSV with friendly column mapping
✅ **Responsive Dashboard** - Works on desktop and tablet

---

## 📝 License

MIT License - Feel free to use and modify!

---

**Made with ❤️ for logistics optimization**

**Questions or issues?** Check QUICK_START.md or INTEGRATION_SUMMARY.txt files.


```bash
python algorithm.py
```
Runs the built-in 15-delivery sample, prints a colored terminal report, saves `results.json` and `results.csv`.

### Run as Flask API
```bash
python app.py
# API at http://127.0.0.1:5000
```

### API Endpoints

#### `GET /api/sample`
Returns the sample dataset result.

#### `POST /api/optimize`
Submit your own delivery list.
```bash
curl -X POST http://127.0.0.1:5000/api/optimize \
  -H "Content-Type: application/json" \
  -d '{
    "num_agents": 3,
    "deliveries": [
      {"location_id": "L-01", "distance": 12, "priority": "High"},
      {"location_id": "L-02", "distance": 8,  "priority": "Medium"}
    ]
  }'
```

#### `GET /api/health`
Health check.

---

## 🧠 Algorithm

### Phase 1 — Sort `O(n log n)`
```
Sort deliveries by:
  1. Priority value ASC  (High=1, Medium=2, Low=3)
  2. Distance ASC        (shorter first, within same priority)
```

### Phase 2 — Min-Heap Greedy Assignment `O(n log k)`
```
Initialize:  agents = [A(0km), B(0km), C(0km)]
             push all agents onto min-heap

For each delivery in sorted list:
    agent = heappop(heap)          ← least loaded agent
    assign delivery to agent
    agent.total += delivery.distance
    heappush(heap, agent)          ← restore heap

Result: urgent deliveries first, workload balanced at every step
```

### Priority Mapping

| Priority | Value | Assigned...      |
|----------|-------|-----------------|
| High     | 1     | First (smallest) |
| Medium   | 2     | Second           |
| Low      | 3     | Last (largest)   |

### Complexity

| Operation  | Complexity   |
|------------|-------------|
| Sort       | O(n log n)  |
| Assignment | O(n log k)  |
| Space      | O(n + k)    |

*n = deliveries, k = agents (3)*

---

## 📊 Expected Output

```
Agent A  →  L-04 (5km), L-03 (22km), L-08 (25km) ...  total: ~63 km
Agent B  →  L-02 (8km), L-01 (12km), L-10 (20km) ...  total: ~62 km
Agent C  →  L-05 (18km), L-06 (7km), L-07 (15km) ...  total: ~64 km
Imbalance: ~2–6 km  (near-optimal balance)
```

---

## ✅ Why This Works

| Property          | Mechanism                                                 |
|-------------------|-----------------------------------------------------------|
| Priority first    | Sorting puts High deliveries at top of queue              |
| Balanced load     | Min-heap always selects the least-loaded agent            |
| Efficient         | O(n log n) — scales to thousands of deliveries            |
| No backtracking   | Greedy, single-pass — simple and fast                     |

---

## ⚠️ Limitations

- Does not guarantee a perfectly equal split (NP-hard to guarantee)
- Distance is the only cost metric (no traffic, time windows, routing)
- Greedy decisions are local — no global optimization

---

## 🚀 Possible Improvements

| Enhancement           | Description                                    |
|-----------------------|------------------------------------------------|
| Time windows          | Add delivery deadlines as constraints          |
| Traffic factor        | Multiply distance by a traffic coefficient     |
| Weighted priority     | Combine priority + distance + urgency score    |
| Google Maps API       | Real road distances, not straight-line         |
| Genetic algorithm     | Global optimization for very large datasets    |
| Multi-depot           | Multiple warehouses, assign nearest agent      |

---

## 🛠️ Tech Stack

| Layer     | Technology                             |
|-----------|----------------------------------------|
| Algorithm | Python 3 — `heapq`, `dataclasses`     |
| API       | Flask + Flask-CORS                     |
| Frontend  | HTML5 + SCSS (inline) + Vanilla JS    |
| Excel     | SheetJS (XLSX parsing in browser)     |
| Fonts     | Syne, IBM Plex Mono, Lato             |

---

*Assessment project — Logistics Delivery Optimization using Min-Heap Greedy Algorithm*
