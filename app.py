from flask import Flask, jsonify, request
import requests
import time
import random
import string

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "message": "Flask API Server",
        "endpoints": [
            "POST /api/sum - Calculate sum of two numbers",
            "GET /api/ping - HTTP GET request to google.com",
            "GET /api/loadtest - Generate load test data"
        ]
    })

@app.route('/api/sum', methods=['POST'])
def calculate_sum():
    """API 1: Calculate sum of two numbers"""
    data = request.get_json()
    
    if not data or 'num1' not in data or 'num2' not in data:
        return jsonify({
            "error": "Please provide num1 and num2 in request body"
        }), 400
    
    try:
        num1 = float(data['num1'])
        num2 = float(data['num2'])
        result = num1 + num2
        
        return jsonify({
            "num1": num1,
            "num2": num2,
            "sum": result
        })
    except ValueError:
        return jsonify({
            "error": "Invalid numbers provided"
        }), 400

@app.route('/api/ping', methods=['GET'])
def ping_google():
    """API 2: HTTP GET request to google.com"""
    try:
        start_time = time.time()
        response = requests.get('https://www.google.com', timeout=5)
        end_time = time.time()
        
        return jsonify({
            "status": "success",
            "url": "https://www.google.com",
            "status_code": response.status_code,
            "response_time_ms": round((end_time - start_time) * 1000, 2),
            "content_length": len(response.content),
            "headers": dict(response.headers)
        })
    except requests.Timeout:
        return jsonify({
            "status": "timeout",
            "message": "Request timed out"
        }), 408
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/api/loadtest', methods=['GET'])
def load_test():
    """API 3: Generate data for load testing"""
    # Simulate processing time
    processing_time = random.uniform(0.1, 0.5)
    time.sleep(processing_time)
    
    # Generate random data
    data_size = request.args.get('size', default=100, type=int)
    data_size = min(data_size, 10000)  # Cap at 10000
    
    random_data = {
        "timestamp": time.time(),
        "processing_time": processing_time,
        "data": [
            {
                "id": i,
                "random_string": ''.join(random.choices(string.ascii_letters + string.digits, k=20)),
                "random_number": random.randint(1, 1000000),
                "random_float": random.uniform(0, 1000)
            }
            for i in range(data_size)
        ]
    }
    
    return jsonify(random_data)

if __name__ == '__main__':
    app.run(debug=True)