import time
import psutil
from flask import Flask, jsonify
from redis import Redis

app = Flask(__name__)

# Connect to Redis using the service name defined in docker-compose
# Redis is the hostname, port 6379 is the default Redis port
redis_client = Redis(host='redis', port=6379, socket_connect_timeout=2)


@app.route('/stats')
def get_stats():
    # Gather system performance metrics
    cpu_usage = psutil.cpu_percent(interval=1)
    memory_usage = psutil.virtual_memory().percent

    # Store the log entry in a Redis list for historical tracking
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] CPU: {cpu_usage}%, MEM: {memory_usage}%"

    try:
        redis_client.lpush('system_logs', log_entry)
        # Keep only the last 100 entries to optimize memory usage
        redis_client.ltrim('system_logs', 0, 99)
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

    return jsonify({
        "status": "success",
        "data": {
            "cpu_usage": cpu_usage,
            "memory_usage": memory_usage,
            "timestamp": timestamp
        }
    })


@app.route('/health')
def health():
    # Health check endpoint for Docker/Orchestrator monitoring
    return jsonify({"status": "healthy"}), 200


if __name__ == "__main__":
    # Listen on all interfaces (0.0.0.0) to allow external access within the container network
    app.run(host="0.0.0.0", port=5000)