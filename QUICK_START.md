# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Start MongoDB
Make sure MongoDB is running on your system. If not installed:
- **Windows**: Download from [mongodb.com](https://www.mongodb.com/try/download/community)
- **macOS**: `brew install mongodb-community && brew services start mongodb-community`
- **Linux**: `sudo systemctl start mongod`

### Step 2: Start the Backend
**Option A: Using the provided script (Windows)**
```cmd
start-backend.bat
```

**Option B: Using PowerShell**
```powershell
.\start-backend.ps1
```

**Option C: Manual start**
```bash
cd backend
pip install -r requirements.txt
python start.py
```

The backend will be available at: **http://localhost:8000**

### Step 3: Start the Frontend
**Option A: Using the provided script (Windows)**
```cmd
start-frontend.bat
```

**Option B: Using PowerShell**
```powershell
.\start-frontend.ps1
```

**Option C: Manual start**
```bash
cd frontend
npm install
npm start
```

The admin dashboard will be available at: **http://localhost:3001**

## 🎯 What You'll See

1. **Backend API**: FastAPI server with automatic documentation at http://localhost:8000/docs
2. **Admin Dashboard**: React application with Tailwind CSS styling
3. **Product Management**: Full CRUD operations for products

## 🔧 API Endpoints

- `GET /api/products` - View all products
- `POST /api/admin/product` - Add new product
- `PUT /api/admin/product/{id}` - Update product
- `DELETE /api/admin/product/{id}` - Delete product

## 📱 Features Available

- ✅ View all products in a table
- ✅ Add new products with forms
- ✅ Edit existing products
- ✅ Delete products with confirmation
- ✅ Responsive design with Tailwind CSS
- ✅ Real-time API communication

## 🚨 Troubleshooting

- **Backend won't start**: Check if MongoDB is running
- **Frontend can't connect**: Ensure backend is running on port 8000
- **Port conflicts**: Change ports in the respective configuration files

## 📚 Next Steps

- Add more product categories
- Implement image upload functionality
- Add search and filtering
- Implement user authentication (if needed)

---

**Happy Administering! 🎉**
