# E-commerce Admin Portal

A combined admin portal and backend for managing women's clothing e-commerce products.

## Project Structure

```
ecommerce-admin/
├── backend/          # FastAPI backend
│   ├── main.py      # Main API application
│   └── requirements.txt
├── frontend/         # React admin dashboard
│   ├── src/
│   │   ├── components/
│   │   │   ├── ProductList.js
│   │   │   ├── AddProduct.js
│   │   │   └── EditProduct.js
│   │   ├── App.js
│   │   └── index.css
│   ├── package.json
│   └── tailwind.config.js
└── README.md
```

## Features

### Admin Frontend
- **Product Management Page**: Table view of all products with edit/delete options
- **Add Product Page**: Form to create new products
- **Edit Product Page**: Form to update existing products
- **Delete Product**: Remove products with confirmation

### Backend API
- `GET /api/products` - List all products
- `GET /api/products/{id}` - Get product details
- `POST /api/admin/product` - Create new product
- `PUT /api/admin/product/{id}` - Update product
- `DELETE /api/admin/product/{id}` - Delete product

## Prerequisites

- Python 3.8+
- Node.js 16+
- MongoDB (running on localhost:27017)

## Setup Instructions

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

### 2. Frontend Setup

```bash
cd frontend
npm install
```

### 3. Start MongoDB

Make sure MongoDB is running on your system. If not, install and start it:

**Windows:**
- Download and install MongoDB from [mongodb.com](https://www.mongodb.com/try/download/community)
- Start MongoDB service

**macOS:**
```bash
brew install mongodb-community
brew services start mongodb-community
```

**Linux:**
```bash
sudo systemctl start mongod
```

## Running the Application

### 1. Start the Backend

```bash
cd backend
python main.py
```

The backend will run on http://localhost:8000

### 2. Start the Frontend

```bash
cd frontend
npm start
```

The admin dashboard will run on http://localhost:3001

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products` | Get all products |
| GET | `/api/products/{id}` | Get product by ID |
| POST | `/api/admin/product` | Create new product |
| PUT | `/api/admin/product/{id}` | Update product |
| DELETE | `/api/admin/product/{id}` | Delete product |

## Product Model

```json
{
  "name": "string",
  "description": "string",
  "price": "number",
  "category": "string",
  "size": ["array of strings"],
  "color": ["array of strings"],
  "stock": "number",
  "image_url": "string (optional)"
}
```

## Usage

1. **View Products**: Navigate to the main page to see all products in a table format
2. **Add Product**: Click "Add New Product" to create a new product
3. **Edit Product**: Click "Edit" on any product row to modify product details
4. **Delete Product**: Click "Delete" on any product row to remove the product

## Notes

- No authentication is required for this admin portal
- The backend connects to MongoDB on localhost:27017
- CORS is configured to allow requests from localhost:3000
- All product operations are performed through the REST API

## Troubleshooting

- **Backend won't start**: Ensure MongoDB is running and accessible
- **Frontend can't connect**: Check that the backend is running on port 8000
- **MongoDB connection issues**: Verify MongoDB is running on the default port 27017
