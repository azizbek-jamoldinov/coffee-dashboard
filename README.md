# Bean There Coffee Co. - Sales Dashboard

A Flask web application for viewing weekly coffee shop sales data with real-time analytics and insights.

## Features

- 📊 **Sales Dashboard** - View daily and weekly sales data
- 💰 **Revenue Tracking** - Monitor total revenue across all products
- 🏆 **Best Seller Analysis** - Identify top-performing items
- 📈 **Item Breakdown** - See sales breakdown by item
- 🎨 **Responsive Design** - Works on desktop and mobile devices

## Project Structure

```
coffee-dashboard/
├── app.py                 # Flask application entry point
├── requirements.txt       # Python dependencies
├── data/                  # Sales data CSV files
│   ├── monday_sales.csv
│   ├── tuesday_sales.csv
│   ├── wednesday_sales.csv
│   ├── thursday_sales.csv
│   └── friday_sales.csv
├── static/
│   └── style.css         # Dashboard styling
└── templates/
    └── dashboard.html    # Main dashboard template
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

The application will start on `http://127.0.0.1:5000`

### 3. View the Dashboard

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## API Endpoints

- **GET** `/` - Displays the main dashboard
- **GET** `/api/summary` - Returns summary statistics as JSON
- **GET** `/api/sales` - Returns all sales data as JSON

## Data Format

CSV files should follow this format:

```
item,quantity,price
Espresso,25,3.50
Latte,40,4.50
Cappuccino,35,4.00
```

## Technologies Used

- **Backend**: Flask (Python web framework)
- **Frontend**: HTML5, CSS3
- **Data**: CSV files
- **Database**: File-based (no external DB required)

## Development

The application runs in debug mode by default. Changes to files will trigger automatic reload.

To disable debug mode, modify `app.py`:
```python
if __name__ == "__main__":
    app.run(debug=False)
```

## License

This project is part of Bean There Coffee Co.

## Support

For issues or questions, please check the Flask documentation at https://flask.palletsprojects.com/
