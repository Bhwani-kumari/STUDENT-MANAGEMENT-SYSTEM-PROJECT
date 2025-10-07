from flask import Flask, request, jsonify
from flask_cors import CORS
import csv
import os

app = Flask(__name__)
CORS(app)  # Allow frontend fetch

RESULTS_CSV = "results.csv"

# Ensure CSV exists
if not os.path.exists(RESULTS_CSV):
    with open(RESULTS_CSV, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id","roll","name","class","subject","marks"])

# Home route
@app.route("/")
def home():
    return "✅ Student Management System Backend Running!"

# Add result
@app.route("/results", methods=["POST"])
def add_result():
    data = request.get_json()
    print("Received data:", data)  # debugging

    # Auto-generate ID
    if os.path.exists(RESULTS_CSV):
        with open(RESULTS_CSV, "r") as f:
            reader = csv.reader(f)
            next(reader, None)  # skip header
            new_id = sum(1 for _ in reader) + 1
    else:
        new_id = 1

    with open(RESULTS_CSV, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            new_id,
            data.get("roll",""),
            data.get("name",""),
            data.get("class",""),
            data.get("subject",""),
            data.get("marks","0")
        ])
    return jsonify({"message":"Result added", "id": new_id})

# Get all results
@app.route("/results", methods=["GET"])
def get_results():
    results = []
    with open(RESULTS_CSV, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            marks = float(row["marks"])
            status = "Pass" if marks >= 33 else "Fail"
            results.append({
                "id": row["id"],
                "roll": row["roll"],
                "name": row["name"],
                "class": row["class"],
                "subject": row["subject"],
                "marks": marks,
                "status": status
            })
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)
