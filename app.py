from flask import Flask, jsonify, request
import csv
from collections import defaultdict

app = Flask(__name__)
DATA_FILE = "practice-data.csv"

def load_summary():
    summary = {}
    with open(DATA_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            customer = row["customer_code"].strip()
            quantity = float(row["quantity"])
            unit_price = float(row["unit_price"])
            tax_rate = float(row["tax_rate"])
            if tax_rate > 1:
                tax_rate = tax_rate / 100
            subtotal = quantity * unit_price
            total = subtotal + (subtotal * tax_rate)

            if customer not in summary:
                summary[customer] = {
                    "customer_code": customer,
                    "total_invoices": 0,
                    "total_quantity": 0,
                    "total_subtotal": 0,
                    "total_amount": 0
                }
            summary[customer]["total_invoices"] += 1
            summary[customer]["total_quantity"] += quantity
            summary[customer]["total_subtotal"] += subtotal
            summary[customer]["total_amount"] += total

    for item in summary.values():
        item["total_quantity"] = round(item["total_quantity"], 2)
        item["total_subtotal"] = round(item["total_subtotal"], 2)
        item["total_amount"] = round(item["total_amount"], 2)
    return summary

@app.route("/")
def home():
    return jsonify({
        "message": "SWYNEX Task 3 Reporting API is running",
        "endpoints": ["/summary", "/summary/<customer_code>", "/customer?customer_code=Customer Code 1"]
    })

@app.route("/summary")
def all_summary():
    summary = load_summary()
    return jsonify({"total_customers": len(summary), "summary": list(summary.values())})

@app.route("/summary/<path:customer_code>")
def customer_summary(customer_code):
    summary = load_summary()
    if customer_code not in summary:
        return jsonify({"error": "Customer not found", "customer_code": customer_code}), 404
    return jsonify(summary[customer_code])

@app.route("/customer")
def customer_by_query():
    customer_code = request.args.get("customer_code", "").strip()
    if not customer_code:
        return jsonify({"error": "customer_code is required"}), 400
    summary = load_summary()
    if customer_code not in summary:
        return jsonify({"error": "Customer not found", "customer_code": customer_code}), 404
    return jsonify(summary[customer_code])

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)