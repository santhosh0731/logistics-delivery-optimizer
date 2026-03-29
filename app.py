
"""
Logistics Delivery Optimizer — Flask REST API
Serves the algorithm results to the HTML frontend.
"""

from flask import Flask, jsonify, request, send_file, render_template_string
from flask_cors import CORS
from algorithm import DeliveryOptimizer
import csv
import io
import json
import os

# Initialize Flask app with static folder
app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)  # Allow frontend to call the API


# ---------------------------------------------------------------------------
# Helper Functions
# ---------------------------------------------------------------------------

def normalize_delivery_data(rows):
    """Normalize delivery data from CSV/JSON with flexible column mapping."""
    alias = {
        'loc': 'location_id', 'location': 'location_id', 'id': 'location_id', 'loc_id': 'location_id',
        'dist': 'distance', 'km': 'distance', 'distance_km': 'distance',
        'pri': 'priority', 'urgency': 'priority', 'level': 'priority'
    }
    
    normalized = []
    for i, row in enumerate(rows):
        n = {}
        
        # Map flexible column names
        for key, value in row.items():
            lower_key = key.lower().replace(' ', '_').replace('-', '_')
            mapped_key = alias.get(lower_key, lower_key)
            if mapped_key not in n:
                n[mapped_key] = value
        
        # Generate location_id if missing
        if 'location_id' not in n or not n['location_id']:
            n['location_id'] = f"L-{str(i+1).zfill(2)}"
        
        # Parse distance as float
        try:
            n['distance'] = float(n.get('distance', 0))
        except (ValueError, TypeError):
            continue
        
        # Normalize priority
        priority = str(n.get('priority', 'Medium')).strip()
        if priority.lower().startswith('h'):
            n['priority'] = 'High'
        elif priority.lower().startswith('l'):
            n['priority'] = 'Low'
        else:
            n['priority'] = 'Medium'
        
        # Only include valid rows
        if n['distance'] > 0:
            normalized.append(n)
    
    return normalized


# ---------------------------------------------------------------------------
# Frontend Routes
# ---------------------------------------------------------------------------

@app.route("/", methods=["GET"])
def index():
    """Serve the frontend dashboard."""
    try:
        with open('static/index.html', 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return jsonify({"error": "Frontend not found"}), 404


# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------

@app.route("/api/upload-csv", methods=["POST"])
def upload_csv():
    """
    POST /api/upload-csv
    Receives CSV file in multipart form data.
    Returns parsed and optimized delivery assignments.
    """
    if 'file' not in request.files:
        return jsonify({"error": "No file provided"}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({"error": "No file selected"}), 400
    
    if not file.filename.lower().endswith('.csv'):
        return jsonify({"error": "Only CSV files are supported"}), 400
    
    try:
        # Read CSV file
        stream = io.StringIO(file.stream.read().decode("utf-8"), newline=None)
        csv_reader = csv.DictReader(stream)
        rows = list(csv_reader)
        
        if not rows:
            return jsonify({"error": "CSV file is empty"}), 400
        
        # Normalize data
        deliveries = normalize_delivery_data(rows)
        
        if not deliveries:
            return jsonify({"error": "No valid delivery data found after parsing"}), 400
        
        # Run optimization
        num_agents = int(request.form.get('num_agents', 3))
        optimizer = DeliveryOptimizer(num_agents=num_agents)
        optimizer.load_from_list(deliveries)
        optimizer.sort_deliveries()
        optimizer.assign()
        
        result = optimizer.get_results()
        result['file_name'] = file.filename
        result['rows_parsed'] = len(rows)
        result['rows_processed'] = len(deliveries)
        
        return jsonify(result)
    
    except Exception as e:
        return jsonify({"error": f"Processing error: {str(e)}"}), 500


@app.route("/api/optimize", methods=["POST"])
def optimize():
    """
    POST /api/optimize
    Body (JSON): { "deliveries": [...], "num_agents": 3 }
    Returns full optimization result.
    """
    body = request.get_json(force=True)
    deliveries = body.get("deliveries", [])
    num_agents = int(body.get("num_agents", 3))

    if not deliveries:
        return jsonify({"error": "No deliveries provided"}), 400

    try:
        optimizer = DeliveryOptimizer(num_agents=num_agents)
        optimizer.load_from_list(deliveries)
        optimizer.sort_deliveries()
        optimizer.assign()
        return jsonify(optimizer.get_results())
    except ValueError as e:
        return jsonify({"error": str(e)}), 422


@app.route("/api/sample", methods=["GET"])
def sample():
    """
    GET /api/sample
    Returns the built-in sample dataset and its optimization result.
    """
    optimizer = DeliveryOptimizer(num_agents=3)
    optimizer.load_sample_data()
    optimizer.sort_deliveries()
    optimizer.assign()
    result = optimizer.get_results()
    result['file_name'] = 'sample_dataset.csv'
    return jsonify(result)


@app.route("/api/health", methods=["GET"])
def health():
    """GET /api/health - Health check endpoint."""
    return jsonify({"status": "ok", "service": "Logistics Optimizer API", "version": "1.0"})


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("\n" + "="*70)
    print("  🚚 Logistics Delivery Optimizer - INTEGRATED BACKEND + FRONTEND")
    print("="*70)
    print("\n  Dashboard: http://localhost:5000")
    print("\n  API Endpoints:")
    print("    GET  /                        - Frontend Dashboard")
    print("    POST /api/upload-csv          - Upload CSV file for optimization")
    print("    POST /api/optimize            - Optimize from JSON deliveries list")
    print("    GET  /api/sample              - Load and optimize sample dataset")
    print("    GET  /api/health              - Health check")
    print("\n  ✅ Everything runs on ONE PORT: 5000")
    print("  ✅ Both backend API and frontend available")
    print("="*70 + "\n")
    app.run(debug=True, port=5000, host='127.0.0.1')
