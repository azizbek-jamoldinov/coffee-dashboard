from flask import Flask

# Create the Flask application
app = Flask(__name__)

# Define a route - what happens when someone visits "/"
@app.route("/")
def home():
    return "Welcome to Bean There Coffee Co. Dashboard!"

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
    Add basic Flask application
    