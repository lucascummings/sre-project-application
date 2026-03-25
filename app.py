from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_sre():
    return "<h1>SRE Case Study: CI/CD Pipeline is Live!</h1>"

@app.route('/health')
def health_check():
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    # The app runs on port 5000 by default
    app.run(host='0.0.0.0', port=5000)