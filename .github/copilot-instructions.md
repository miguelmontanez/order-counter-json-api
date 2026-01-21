# Order Counter URL Generator - Project Instructions

## Project Overview
A Python Flask API that generates JSON URLs displaying total orders and integrates with Smirl Order Counter system.

## Project Structure
- **app.py** - Flask application with route handlers
- **orders.py** - OrderManager class for data operations
- **requirements.txt** - Python dependencies
- **data/orders.json** - Orders data storage (auto-created)
- **README.md** - Complete documentation

## Setup Status

### ✅ Project Scaffolded
- Flask-based REST API created
- CORS enabled for cross-origin requests
- JSON data persistence implemented

### ✅ Dependencies Configured
- Flask 2.3.0
- Flask-CORS 4.0.0
- python-dotenv 1.0.0
- requests 2.31.0

### Next Steps

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**:
   ```bash
   python app.py
   ```
   Server will start at http://localhost:5000

3. **Access the API**:
   - Home: http://localhost:5000/
   - Total Orders (Smirl Integration): http://localhost:5000/api/orders/total
   - All Orders: http://localhost:5000/api/orders
   - Stats: http://localhost:5000/api/orders/stats

## Key Features

✅ **Smirl Order Counter Integration** - `/api/orders/total` endpoint
✅ **RESTful API** - Full CRUD operations for orders
✅ **Order Statistics** - Comprehensive analytics endpoint
✅ **JSON Persistence** - Orders stored in JSON file
✅ **CORS Support** - Cross-origin request handling
✅ **Error Handling** - Proper HTTP status codes and error messages

## API Endpoints

1. **GET /** - Home endpoint with API info
2. **GET /api/orders/total** - Total orders count (Smirl)
3. **GET /api/orders** - All orders
4. **GET /api/orders/<id>** - Specific order
5. **POST /api/orders** - Create new order
6. **GET /api/orders/stats** - Order statistics

## Environment Variables
- `FLASK_APP` - app.py
- `FLASK_ENV` - development/production
- `DEBUG` - True/False
- `HOST` - Server host (0.0.0.0)
- `PORT` - Server port (5000)

## Tasks Available (VS Code)
- **Install Dependencies** - Setup Python packages
- **Run Flask Server** - Start development server
- **Run with Gunicorn** - Production server
- **Check Code Style** - Validate Python syntax

## Integration with Smirl Order Counter
Use this JSON URL in Smirl configuration:
```
http://your-server:5000/api/orders/total
```

Returns: `{ "total_orders": <count>, "timestamp": <iso-time>, "integration": "Smirl Order Counter" }`

---
**Created**: January 20, 2026
**Version**: 1.0.0
