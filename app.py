"""
Bean There Coffee Co. - Sales Dashboard
A Flask web application for viewing coffee shop sales data.
"""

from flask import Flask, render_template, jsonify
import csv
import os

app = Flask(__name__)


def load_sales_data():
    """Load all CSV files from the data directory."""
    all_sales = []
    data_dir = "data"

    # Check if data directory exists
    if not os.path.exists(data_dir):
        return []

    # Get all CSV files
    for filename in sorted(os.listdir(data_dir)):
        if filename.endswith(".csv"):
            day_name = filename.replace("_sales.csv", "").capitalize()
            filepath = os.path.join(data_dir, filename)

            day_sales = []
            with open(filepath, "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    day_sales.append({
                        "item": row["item"],
                        "quantity": int(row["quantity"]),
                        "price": float(row["price"]),
                        "revenue": int(row["quantity"]) * float(row["price"])
                    })

            all_sales.append({
                "day": day_name,
                "sales": day_sales
            })

    return all_sales


def calculate_summary(all_sales):
    """Calculate summary statistics from sales data."""
    total_revenue = 0
    total_items = 0
    item_totals = {}

    for day_data in all_sales:
        for sale in day_data["sales"]:
            total_revenue += sale["revenue"]
            total_items += sale["quantity"]

            item_name = sale["item"]
            if item_name not in item_totals:
                item_totals[item_name] = {"quantity": 0, "revenue": 0}
            item_totals[item_name]["quantity"] += sale["quantity"]
            item_totals[item_name]["revenue"] += sale["revenue"]

    # Handle empty data case
    if not item_totals:
        return {
            "total_revenue": 0,
            "total_items": 0,
            "item_totals": {},
            "best_seller": "N/A",
            "best_seller_qty": 0
        }

    # Find best seller
    best_seller = max(item_totals.items(), key=lambda x: x[1]["quantity"])

    return {
        "total_revenue": round(total_revenue, 2),
        "total_items": total_items,
        "item_totals": item_totals,
        "best_seller": best_seller[0],
        "best_seller_qty": best_seller[1]["quantity"]
    }


@app.route("/")
def home():
    """Render the main dashboard page."""
    sales_data = load_sales_data()
    summary = calculate_summary(sales_data)
    return render_template("dashboard.html", sales=sales_data, summary=summary)


@app.route("/api/summary")
def api_summary():
    """Return summary data as JSON."""
    sales_data = load_sales_data()
    summary = calculate_summary(sales_data)
    return jsonify(summary)


@app.route("/api/sales")
def api_sales():
    """Return all sales data as JSON."""
    sales_data = load_sales_data()
    return jsonify(sales_data)


if __name__ == "__main__":
    app.run(debug=True)
