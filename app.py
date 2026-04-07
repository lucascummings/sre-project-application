# --- ZONE 1: IMPORTS ---
# Add your new logging import here
from flask import Flask
from prometheus_flask_exporter import PrometheusMetrics 
from logstash_async.handler import AsynchronousLogstashHandler # <--- ADD THIS
import logging

app = Flask(__name__)

# --- ZONE 2: PROMETHEUS SETUP (DO NOT TOUCH) ---
# This is what makes your Grafana dashboard work. 
# Keep this exactly as it is.
metrics = PrometheusMetrics(app)

# --- ZONE 3: LOGGING SECTION ---
# Use the full DNS name of the headless service
logstash_host = 'logstash-logstash-headless.monitoring.svc.cluster.local' 
# Headless services for Logstash typically listen on 9600 for API/Data
logstash_port = 9600

logger = logging.getLogger('flask-app-logger')
logger.setLevel(logging.INFO)

async_handler = AsynchronousLogstashHandler(
    host=logstash_host, 
    port=logstash_port, 
    database_path=None
)
logger.addHandler(async_handler)
# ----------------------------------------------

@app.route('/')
def hello_sre():
    # This sends a "shout-out" to Logstash every time someone visits the page
    logger.info("Homepage was accessed", extra={'status': 'live', 'version': '1.1'})
    return "<h1>SRE Case Study: CI/CD Pipeline is Live! THIS IS SO HARD!</h1>"

@app.route('/health')
def health_check():
    # Useful for seeing "heartbeat" logs in Kibana
    logger.info("Health check triggered")
    return {"status": "healthy"}, 200

if __name__ == "__main__":
    # The app runs on port 5000 by default
    app.run(host='0.0.0.0', port=5000)