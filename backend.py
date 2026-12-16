import os
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)
FOLDER = os.path.dirname(os.path.abspath(__file__))

def case(name, body, expected):
    return {"name": name, "body": body, "expected": expected}

TESTS = [
    case("Valid user", {"name": "Ram", "age": 20}, 201),
    case("Missing name", {"age": 20}, 400),
    case("Missing age", {"name": "Ram"}, 400),
    case("Invalid name", {"name": 123, "age": 20}, 400),
    case("Invalid age", {"name": "Ram", "age": "abc"}, 400),
    case("Age zero", {"name": "Ram", "age": 0}, 400),
    case("Boundary age 1", {"name": "Ram", "age": 1}, 201),
    case("Boundary age 120", {"name": "Ram", "age": 120}, 201),
    case("Age above limit", {"name": "Ram", "age": 121}, 400),
]

# Serves the frontend
@app.get('/')
def home():
    return send_from_directory(FOLDER, 'frontend.html')

# The API being tested
@app.post('/api/user')
def create_user():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Invalid JSON"), 400
    name, age = data.get('name'), data.get('age')
    if not isinstance(name, str) or not name.strip():
        return jsonify(error="Invalid name"), 400
    if type(age) is not int or not 1 <= age <= 120:
        return jsonify(error="Age must be a number from 1 to 120"), 400
    return jsonify(message="User added", name=name, age=age), 201

# Connector 1: frontend loads the test cases
@app.get('/api/tests')
def get_tests():
    return jsonify(TESTS)

# Connector 2: frontend sends test cases, backend runs them
@app.post('/api/run')
def run_tests():
    cases = request.get_json(silent=True)
    if not isinstance(cases, list):
        return jsonify(error="Send a list of test cases"), 400
    client = app.test_client()
    results = []
    for c in cases:
        if not isinstance(c, dict):
            return jsonify(error="Each test case must be an object"), 400
        r = client.post('/api/user', json=c.get('body'))
        results.append({"name": c.get('name'), "expected": c.get('expected'),
                        "actual": r.status_code, "response": r.get_json(),
                        "passed": r.status_code == c.get('expected')})
    return jsonify(results)

if __name__ == '__main__':
    app.run(port=5000)
