# Automated API Testing Framework

A Python-based Automated API Testing Framework developed using Flask, HTML, CSS, and JavaScript. The application provides a simple web interface to create, execute, and validate API test cases automatically.

The framework tests a sample REST API by sending JSON requests, checking HTTP response status codes, and comparing actual results with expected results.

## Features

- **Automated Test Execution:** Execute multiple API test cases with a single click.
- **Predefined Test Cases:** Includes 9 predefined test cases for different input conditions.
- **Custom Test Cases:** Add new test cases through the web interface.
- **Input Validation:** Tests missing fields, invalid data types, and boundary values.
- **Status Code Validation:** Compares expected and actual HTTP status codes.
- **Test Result Reporting:** Displays individual PASS/FAIL results.
- **Web-Based Interface:** Simple interface for managing and viewing test results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework and API development |
| HTML | Web page structure |
| CSS | Frontend styling |
| JavaScript | Frontend functionality and API communication |
| JSON | API request and response data |

## Project Structure

```text
Automated-API-Testing-Framework/
│
├── backend.py
├── frontend.html
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/syedhammad-nr/Automated-API-Testing-Framework.git
```

### 2. Navigate to the Project Directory

```bash
cd Automated-API-Testing-Framework
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python backend.py
```

### 5. Open the Application

Open your browser and visit:

```text
http://127.0.0.1:5000
```

The application will display the API testing interface.

## How It Works

1. The Flask backend starts the web application and provides the API endpoints.
2. The frontend retrieves predefined test cases from the backend.
3. Users can add custom test cases by providing a test name, expected status code, and JSON request body.
4. When the user clicks **Run All Tests**, the frontend sends the test cases to the backend.
5. The backend executes each test against the sample API using Flask's built-in test client.
6. The actual HTTP status code is compared with the expected status code.
7. The results are displayed on the frontend as PASS or FAIL.

## API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the web interface |
| POST | `/api/user` | Accepts and validates user data |
| GET | `/api/tests` | Retrieves predefined test cases |
| POST | `/api/run` | Executes the submitted test cases |

## Test Scenarios

The framework includes 9 predefined test scenarios:

| Test Case | Expected Status |
|---|---|
| Valid user details | 201 Created |
| Missing name | 400 Bad Request |
| Missing age | 400 Bad Request |
| Invalid name data type | 400 Bad Request |
| Invalid age data type | 400 Bad Request |
| Age equal to zero | 400 Bad Request |
| Minimum valid age (1) | 201 Created |
| Maximum valid age (120) | 201 Created |
| Age above the limit (121) | 400 Bad Request |

## Sample API Validation

The sample API accepts user details in JSON format.

**Example Request:**

```json
{
    "name": "Sita",
    "age": 30
}
```

**Successful Response:**

HTTP Status Code: `201 Created`

```json
{
    "message": "User added",
    "name": "Sita",
    "age": 30
}
```

Invalid inputs return HTTP status code `400 Bad Request`.

## Future Enhancements

- Support for PUT, PATCH, and DELETE requests.
- Response time measurement.
- Export test results in CSV or PDF format.
- Custom API endpoint configuration.
- Test execution history and reporting.
- Support for custom request headers.

## Project Information

**Project Name:** Automated API Testing Framework

**Domain:** Software Testing and Automation

**Developed Using:** Python Flask and Web Technologies

**Purpose:** To simplify API testing through automated test execution and response validation.

---

*Developed as an educational project to understand API development, testing automation, HTTP status codes, and frontend-backend integration.*
