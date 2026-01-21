# FastAPI Issue Tracker

A lightweight, RESTful API for managing issues built with FastAPI. This application provides a simple and efficient way to track issues with support for creating, reading, updating, and deleting issues.

## Features

- ✅ **CRUD Operations**: Create, read, update, and delete issues
- 🏷️ **Issue Management**: Track issues with title, description, priority, and status
- 📊 **Priority Levels**: Support for low, medium, and high priority issues
- 🔄 **Status Tracking**: Track issue status (open, in_progress, closed)
- ⚡ **Performance Monitoring**: Built-in middleware to measure request processing time
- 🔒 **CORS Support**: Configured for cross-origin requests (development mode)
- 📝 **Data Validation**: Pydantic models for request/response validation
- 💾 **JSON Storage**: Simple file-based storage for easy setup and portability

## Tech Stack

- **FastAPI** - Modern, fast web framework for building APIs
- **Pydantic** - Data validation using Python type annotations
- **Uvicorn** - ASGI server for running the application
- **Python 3.12+** - Programming language

## Installation

### Prerequisites

- Python 3.12 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd FastAPI-Issue-tracker
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install fastapi uvicorn pydantic
```

Or install from requirements.txt:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Application

Start the development server:

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API Endpoints

All endpoints are prefixed with `/api/v1/issues`

### Get All Issues
```http
GET /api/v1/issues/
```

**Response**: List of all issues

### Get Issue by ID
```http
GET /api/v1/issues/{issue_id}
```

**Response**: Single issue object

### Create Issue
```http
POST /api/v1/issues/
Content-Type: application/json

{
  "title": "Fix login bug",
  "description": "Users cannot log in with email",
  "priority": "high"
}
```

**Response**: Created issue with generated ID

### Update Issue
```http
PUT /api/v1/issues/{issue_id}
Content-Type: application/json

{
  "title": "Updated title",
  "description": "Updated description",
  "priority": "medium",
  "status": "in_progress"
}
```

**Response**: Updated issue object

### Delete Issue
```http
DELETE /api/v1/issues/{issue_id}
```

**Response**: 204 No Content

## Data Models

### IssueCreate
- `title` (str): Issue title (3-100 characters)
- `description` (str): Issue description (5-1000 characters)
- `priority` (IssuePriority): Priority level - `low`, `medium`, or `high` (default: `medium`)

### IssueUpdate
- `title` (str, optional): Updated title
- `description` (str, optional): Updated description
- `priority` (IssuePriority, optional): Updated priority
- `status` (IssueStatus, optional): Updated status

### IssueOut
- `id` (str): Unique issue identifier (UUID)
- `title` (str): Issue title
- `description` (str): Issue description
- `priority` (IssuePriority): Priority level
- `status` (IssueStatus): Current status

### Enums

**IssueStatus**: `open`, `in_progress`, `closed`

**IssuePriority**: `low`, `medium`, `high`

## Example Requests

### Create an Issue
```bash
curl -X POST "http://localhost:8000/api/v1/issues/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Implement user authentication",
    "description": "Add JWT-based authentication system",
    "priority": "high"
  }'
```

### Get All Issues
```bash
curl -X GET "http://localhost:8000/api/v1/issues/"
```

### Update an Issue
```bash
curl -X PUT "http://localhost:8000/api/v1/issues/{issue_id}" \
  -H "Content-Type: application/json" \
  -d '{
    "status": "in_progress",
    "priority": "high"
  }'
```

### Delete an Issue
```bash
curl -X DELETE "http://localhost:8000/api/v1/issues/{issue_id}"
```

## Project Structure

```
FastAPI-Issue-tracker/
├── app/
│   ├── middleware/
│   │   └── timer.py          # Request timing middleware
│   ├── routes/
│   │   └── issues.py         # Issue CRUD routes
│   ├── schema.py             # Pydantic models
│   └── storage.py            # JSON file storage utilities
├── data/
│   └── issues.json           # Issue data storage
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## Features in Detail

### Request Timing Middleware
The application includes middleware that measures the processing time for each request and adds it to the response headers as `X-Process-Time`.

### Data Storage
Issues are stored in a JSON file (`data/issues.json`). The storage module handles file creation and data persistence automatically.

### CORS Configuration
CORS is configured to allow all origins in development. **Important**: Restrict this in production for security.

## Development

### Code Style
The project follows FastAPI and Python best practices:
- Type hints for all function signatures
- Pydantic models for validation
- Async/await for I/O operations
- Functional programming patterns

### Adding New Features
1. Define Pydantic models in `app/schema.py`
2. Add routes in `app/routes/issues.py`
3. Update storage functions in `app/storage.py` if needed

## Production Considerations

Before deploying to production:

1. **Security**:
   - Restrict CORS origins to specific domains
   - Add authentication/authorization
   - Use environment variables for configuration

2. **Database**:
   - Consider migrating from JSON file storage to a proper database (PostgreSQL, MySQL, etc.)
   - Implement connection pooling

3. **Performance**:
   - Add caching (Redis)
   - Implement rate limiting
   - Add request logging and monitoring

4. **Deployment**:
   - Use a production ASGI server (Gunicorn with Uvicorn workers)
   - Set up reverse proxy (Nginx)
   - Configure SSL/TLS

## License

This project is open source and available under the MIT License.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Created as a FastAPI learning project and issue tracking solution.
