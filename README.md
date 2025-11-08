# Food Processing Management System

A comprehensive Django web application for managing food processing workflows with AI-powered quality prediction and real-time analytics.


## 🌐 Application URLs

### Base URL: `http://127.0.0.1:8000/`

### 🔐 Authentication URLs
- **Registration**: `http://127.0.0.1:8000/register/`
- **Login**: `http://127.0.0.1:8000/login/`
- **Logout**: `http://127.0.0.1:8000/logout/`

### 📊 Main Application URLs
- **Home Page**: `http://127.0.0.1:8000/`
- **Dashboard**: `http://127.0.0.1:8000/dashboard/`
- **Food Items List**: `http://127.0.0.1:8000/food-items/`
- **Add Food Item**: `http://127.0.0.1:8000/food-items/create/`
- **My Tasks (Staff)**: `http://127.0.0.1:8000/my-tasks/`

### ℹ️ Information Pages
- **About Us**: `http://127.0.0.1:8000/about/`
- **Contact Us**: `http://127.0.0.1:8000/contact/`
- **Help & Documentation**: `http://127.0.0.1:8000/help/`

### 🔧 Admin Panel
- **Admin Dashboard**: `http://127.0.0.1:8000/admin/`

## 🌟 Features

### 🔐 Authentication & Authorization
- Separate login for Admin and Processing Staff
- Role-based access control
- Secure user registration and authentication

### 🍎 Food Processing Workflow
- **5-Stage Processing**: Raw → Cleaned → Processed → Packed → Dispatched
- Visual progress indicators and status badges
- Real-time stage updates
- Processing history logs

### 🤖 AI Quality Prediction
- Intelligent quality assessment based on temperature and humidity
- Optimal conditions: 2°C-8°C temperature, 30%-60% humidity
- Automatic quality status updates
- Prediction history tracking

### 📊 Smart Dashboard
- Real-time statistics and analytics
- Interactive charts (Chart.js integration)
- Processing stage distribution
- Quality status overview
- Daily production metrics

### 👨‍💼 Staff Management
- Task assignment and tracking
- Role-specific dashboards
- My Tasks page for staff members
- Progress monitoring

### 🎨 Modern UI/UX
- Bootstrap 5 responsive design
- Mobile-friendly interface
- Professional color scheme
- Interactive modals and forms

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

#### Step 1: Clone the Repository
```bash
git clone https://github.com/Raghavgupta2003/food-processing.git
cd food-processing
```

#### Step 2: Set Up Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install django pillow django-crispy-forms crispy-bootstrap5
```

#### Step 4: Database Setup
```bash
# Create database migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser (follow prompts)
python manage.py createsuperuser
```

#### Step 5: Run the Development Server
```bash
python manage.py runserver
```

#### Step 6: Access the Application
- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📋 Complete Setup Guide for New Systems

### For Systems Without Python/Django:

#### 1. Install Python
**Windows:**
- Download from [python.org](https://www.python.org/downloads/)
- During installation, CHECK "Add Python to PATH"
- Verify installation: `python --version`

**Mac:**
```bash
# Using Homebrew
brew install python

# Or download from python.org
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

#### 2. Verify Installation
```bash
python --version
pip --version
```

#### 3. Project Setup (Repeat from Quick Start)
```bash
# Clone project
git clone https://github.com/Raghavgupta2003/food-processing.git
cd food-processing

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install packages
pip install django pillow django-crispy-forms crispy-bootstrap5

# Database setup
python manage.py makemigrations
python manage.py migrate

# Create admin user
python manage.py createsuperuser
# Follow prompts to create username, email, password

# Run server
python manage.py runserver
```

## 🧪 Complete Functionality Testing Guide

### 1. Start Testing Sequence

**Step 1: Access Home Page**
- URL: `http://127.0.0.1:8000/`
- Verify: Hero section, navigation menu, responsive design

**Step 2: User Registration**
- URL: `http://127.0.0.1:8000/register/`
- Test Admin Registration:
  - Username: `admin`
  - Email: `admin@example.com`
  - Password: `admin123`
  - User Type: `Administrator`
- Test Staff Registration:
  - Username: `staff1`
  - Email: `staff1@example.com`
  - Password: `staff123`
  - User Type: `Processing Staff`

**Step 3: Login Testing**
- URL: `http://127.0.0.1:8000/login/`
- Login as `admin` with password `admin123`
- Verify redirect to dashboard

### 2. Admin Features Testing

**Step 4: Setup Food Categories**
- Go to Admin Panel: `http://127.0.0.1:8000/admin/`
- Add categories: Fruits, Vegetables, Dairy, Meat, Grains

**Step 5: Create Food Items**
- URL: `http://127.0.0.1:8000/food-items/create/`
- Create sample items:
  - Batch ID: `BATCH001`, Name: `Apple Juice`, Category: `Fruits`
  - Batch ID: `BATCH002`, Name: `Carrot Juice`, Category: `Vegetables`
  - Assign to staff user

**Step 6: Dashboard Testing**
- URL: `http://127.0.0.1:8000/dashboard/`
- Check: Statistics cards, charts, quick actions

### 3. Processing Workflow Testing

**Step 7: Update Processing Stages**
- Go to: `http://127.0.0.1:8000/food-items/`
- For each item, test stage progression:
  - Raw → Cleaned → Processed → Packed → Dispatched
- Verify: Progress bars, color badges, stage updates

**Step 8: AI Quality Prediction**
- Click "Quality Check" on any food item
- **Test Case 1 (PASS)**:
  - Temperature: `5`, Humidity: `45`
  - Expected: ✅ PASSED
- **Test Case 2 (FAIL)**:
  - Temperature: `12`, Humidity: `75`
  - Expected: ❌ FAILED

### 4. Staff Role Testing

**Step 9: Staff Login**
- Logout from admin
- Login as `staff1` with password `staff123`
- URL: `http://127.0.0.1:8000/login/`

**Step 10: Staff Features**
- Verify "My Tasks" page: `http://127.0.0.1:8000/my-tasks/`
- Test staff permissions:
  - Can update stages ✅
  - Can do quality checks ✅
  - Cannot add/delete items ✅

### 5. Additional Features Testing

**Step 11: Information Pages**
- About Us: `http://127.0.0.1:8000/about/`
- Contact Us: `http://127.0.0.1:8000/contact/` (test form submission)
- Help: `http://127.0.0.1:8000/help/`

**Step 12: Admin Panel Features**
- URL: `http://127.0.0.1:8000/admin/`
- Test all admin sections:
  - User management
  - Food categories
  - Food items with filters
  - Quality checks history
  - Processing logs
  - Contact messages

### 6. Final Verification

**Step 13: Complete System Check**
- ✅ All URLs accessible
- ✅ User roles working correctly
- ✅ CRUD operations functional
- ✅ AI prediction accurate
- ✅ Charts updating
- ✅ Responsive design
- ✅ Form validations
- ✅ Error handling

## 🗂️ Project Structure
```
food-processing/
├── manage.py
├── food_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── food_app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── forms.py
├── templates/
│   └── food_app/
│       ├── base.html
│       ├── dashboard.html
│       ├── food_item_list.html
│       └── ...
├── static/
│   ├── css/
│   ├── js/
│   └── images/
└── media/
```

## 🗃️ Database Models
- **UserProfile**: Extended user model with role management
- **FoodCategory**: Food product categories
- **FoodItem**: Main food processing records
- **QualityCheck**: AI prediction results and readings
- **ProcessingLog**: Stage change history
- **ContactMessage**: Contact form submissions

## 🎯 Key Technologies
- **Backend**: Django 5.2, Python 3.8+
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Database**: SQLite3
- **Charts**: Chart.js
- **Styling**: Bootstrap 5, Font Awesome
- **Forms**: Django Crispy Forms

## 🔧 Admin Features
- User management
- Food category management
- View all processing logs
- Monitor quality predictions
- Contact message management

## 👥 User Roles

### Administrator
- Full system access
- User management
- Food item CRUD operations
- System monitoring

### Processing Staff
- View assigned tasks
- Update processing stages
- Perform quality checks
- Limited to assigned items

## 📞 Support
For issues or questions:
1. Check the Help page in the application: `http://127.0.0.1:8000/help/`
2. Review this README documentation
3. Contact through the application's contact form: `http://127.0.0.1:8000/contact/`

## 🚀 Deployment Ready
This application is production-ready and can be deployed on:
- Heroku
- PythonAnywhere
- AWS EC2
- DigitalOcean
- Any WSGI-compatible hosting

## 📄 License
This project is developed for educational purposes as a college assignment.

## 👨‍💻 Developer
- **Raghav Gupta**
- GitHub: [Raghavgupta2003](https://github.com/Raghavgupta2003)
- Project Repository: [food-processing](https://github.com/Raghavgupta2003/food-processing.git)

---

**🎉 Congratulations! Your Food Processing Management System is ready to use!**

**Quick Access:**
- **Start Here**: http://127.0.0.1:8000/
- **Register**: http://127.0.0.1:8000/register/
- **Admin**: http://127.0.0.1:8000/admin/