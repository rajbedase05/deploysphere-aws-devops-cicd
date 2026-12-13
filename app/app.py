
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return """
    <h1>Welcome to DeploySphere!</h1>
    <p>My AWS CI/CD Automation Project</p>
    <p>Application is running successfully.</p>
    """

# Health check API
@app.route("/health")
def health():
    return jsonify({
        "application": "DeploySphere",
        "status": "Healthy"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
