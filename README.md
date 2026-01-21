# Order Counter URL Generator

A Python Flask API that generates JSON URLs displaying total orders and integrates seamlessly with the Smirl Order Counter system.

## Features

- **JSON API Endpoints**: RESTful API for order management
- **Smirl Order Counter Integration**: Dedicated endpoint for total order count
- **Order Management**: Create, read, update, and delete orders
- **Order Statistics**: Get comprehensive order analytics
- **CORS Support**: Cross-origin request handling
- **Persistent Storage**: JSON-based data persistence

## Project Structure

```
generator-order-url/
├── app.py                 # Flask application and route handlers
├── orders.py             # OrderManager class for data operations
├── requirements.txt      # Python dependencies
├── .env.example          # Example environment variables
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── data/
│   └── orders.json       # Orders data storage (auto-created)
└── .vscode/
    └── tasks.json        # VS Code tasks configuration
```

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or navigate to the project directory**:
```bash
cd c:\Users\vm_user\Documents\WorkSpace\generator-order-url
```

2. **Create a virtual environment** (optional but recommended):
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # macOS/Linux
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Configure environment variables**:
```bash
copy .env.example .env
# Edit .env as needed
```

## Running the Server

### Development Mode

```bash
python app.py
```

The server will start at `http://localhost:5000`

### Using Flask CLI

```bash
flask run
```

## API Endpoints

### 1. **Home Endpoint**
```
GET /
```
Returns API information and available endpoints.

**Response**:
```json
{
  "status": "success",
  "message": "Order Counter API",
  "version": "1.0.0",
  "endpoints": { ... }
}
```

### 2. **Get Total Orders** (Smirl Integration)
```
GET /api/orders/total
```
Returns total number of orders in JSON format.

**Response**:
```json
{
  "status": "success",
  "total_orders": 5,
  "timestamp": "2026-01-20T10:30:00.123456",
  "integration": "Smirl Order Counter"
}
```

### 3. **Get All Orders**
```
GET /api/orders
```
Returns all orders with detailed information.

**Response**:
```json
{
  "status": "success",
  "count": 5,
  "orders": [
    {
      "id": "uuid",
      "customer_name": "John Doe",
      "product": "Product Name",
      "amount": 99.99,
      "status": "completed",
      "created_at": "2026-01-20T10:00:00.000000",
      "updated_at": "2026-01-20T10:00:00.000000"
    }
  ],
  "timestamp": "2026-01-20T10:30:00.123456"
}
```

### 4. **Get Specific Order**
```
GET /api/orders/<order_id>
```
Returns a specific order by ID.

### 5. **Create New Order**
```
POST /api/orders
Content-Type: application/json

{
  "customer_name": "Jane Smith",
  "amount": 199.99,
  "product": "Premium Package",
  "status": "pending"
}
```

**Response**:
```json
{
  "status": "success",
  "message": "Order created successfully",
  "order": { ... },
  "timestamp": "2026-01-20T10:30:00.123456"
}
```

### 6. **Get Order Statistics**
```
GET /api/orders/stats
```
Returns comprehensive order statistics.

**Response**:
```json
{
  "status": "success",
  "stats": {
    "total_orders": 5,
    "total_revenue": 999.95,
    "average_order_value": 199.99,
    "orders_by_status": {
      "completed": 3,
      "pending": 2
    },
    "recent_orders": [ ... ]
  },
  "timestamp": "2026-01-20T10:30:00.123456"
}
```

## Usage Examples

### Using cURL

```bash
# Get total orders (Smirl Integration)
curl http://localhost:5000/api/orders/total

# Get all orders
curl http://localhost:5000/api/orders

# Create new order
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "John Doe",
    "amount": 99.99,
    "product": "Standard Package",
    "status": "pending"
  }'

# Get order statistics
curl http://localhost:5000/api/orders/stats
```

### Using Python Requests

```python
import requests

# Get total orders
response = requests.get('http://localhost:5000/api/orders/total')
data = response.json()
print(f"Total Orders: {data['total_orders']}")

# Create new order
order_data = {
    "customer_name": "Jane Smith",
    "amount": 199.99,
    "product": "Premium Package",
    "status": "pending"
}
response = requests.post('http://localhost:5000/api/orders', json=order_data)
print(response.json())
```

## Smirl Order Counter Integration

The `/api/orders/total` endpoint is specifically designed for integration with Smirl Order Counter. Use this URL in your Smirl configuration:

```
http://your-server:5000/api/orders/total
```

This endpoint returns:
- `total_orders`: Current count of all orders
- `timestamp`: ISO 8601 formatted timestamp
- `integration`: Identifies this as Smirl integration

## Data Storage

Orders are stored in `data/orders.json`. The file is automatically created on first run. Each order contains:

```json
{
  "id": "unique-uuid",
  "customer_name": "string",
  "product": "string",
  "amount": "float",
  "status": "string",
  "created_at": "ISO 8601 timestamp",
  "updated_at": "ISO 8601 timestamp"
}
```

## Configuration

Edit `.env` file to customize:

- `FLASK_ENV`: Set to 'production' for deployment
- `DEBUG`: Set to False for production
- `HOST`: Server host address (default: 0.0.0.0)
- `PORT`: Server port (default: 5000)
- `DATA_FILE`: Path to orders JSON file

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK`: Successful GET request
- `201 Created`: Successful POST request
- `400 Bad Request`: Invalid request data
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Security Considerations

For production deployment:

1. Set `DEBUG = False` in `.env`
2. Use HTTPS instead of HTTP
3. Implement authentication/authorization
4. Validate and sanitize all inputs
5. Use environment variables for sensitive data
6. Implement rate limiting
7. Add proper logging and monitoring

## Development

### Running Tests

```bash
# Add test cases as needed
python -m pytest tests/
```

### Code Style

Follow PEP 8 style guidelines for Python code.

## Deployment

### Using Gunicorn (Production)

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Using Docker (Optional)

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

Build and run:
```bash
docker build -t order-counter .
docker run -p 5000:5000 order-counter
```

## Troubleshooting

### Port Already in Use
Change the port in `.env` or use:
```bash
python app.py --port 5001
```

### Module Not Found
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Data File Issues
Delete `data/orders.json` and restart the server to reset:
```bash
rm data/orders.json
python app.py
```

## Support

For issues or questions, please refer to the inline code documentation or contact the development team.

## License

This project is created for Smirl Order Counter integration.

---

**Last Updated**: January 20, 2026
**Version**: 1.0.0
