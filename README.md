# Student Management System

A complete Django-based Student Management System with full CRUD (Create, Read, Update, Delete) functionality, built with SQLite database and Bootstrap UI.

## 🎯 Project Overview

This Student Management System allows educational institutions to manage student records efficiently. It provides a user-friendly web interface for adding, viewing, editing, and deleting student information.

## ✨ Features

### Core Features
- ✅ **Student Management**: Add, view, edit, and delete student records
- ✅ **Responsive Design**: Mobile-friendly Bootstrap interface
- ✅ **Admin Panel**: Django admin for advanced management
- ✅ **Form Validation**: Built-in validation for data integrity
- ✅ **Success Messages**: User feedback for all operations
- ✅ **Search & Filter**: Admin panel search functionality

### Student Information Fields
- **Name** (Required)
- **Email** (Required, Unique)
- **Phone Number**
- **Course**
- **Registration Date**
- **Address** (Optional)
- **Profile Picture** (Optional, with media support)

## 🛠️ Technology Stack

- **Backend**: Django 4.2.7
- **Database**: SQLite
- **Frontend**: Bootstrap 5.3.0
- **Image Processing**: Pillow
- **Language**: Python 3.11+

## 📋 Prerequisites

Before running this project, make sure you have:

- Python 3.8 or higher installed
- pip (Python package installer)
- Git (for cloning the repository)

## 🚀 Installation & Setup

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd studetnmanagementsystem
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Create Superuser (Admin)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin account:
- Username: (e.g., admin)
- Email: (optional)
- Password: (create a strong password)

### Step 5: Run the Development Server
```bash
python manage.py runserver
```

### Step 6: Access the Application
Open your web browser and navigate to:
- **Main Application**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
studetnmanagementsystem/
├── config/                     # Django project settings
│   ├── settings.py            # Project configuration
│   ├── urls.py                # Main URL routing
│   └── wsgi.py                # WSGI configuration
├── students/                   # Students app
│   ├── models.py              # Student model definition
│   ├── views.py               # View functions
│   ├── urls.py                # App URL routing
│   ├── admin.py               # Admin panel configuration
│   └── templates/students/    # HTML templates
│       ├── student_list.html  # Student listing page
│       ├── add_student.html   # Add student form
│       ├── edit_student.html  # Edit student form
│       └── delete_student.html # Delete confirmation
├── static/                     # Static files (CSS, JS, images)
├── media/                      # User uploaded files
├── templates/                  # Base templates
├── requirements.txt            # Python dependencies
├── manage.py                   # Django management script
└── README.md                   # This file
```

## 🎮 How to Use

### For Regular Users

1. **View Students**
   - Go to http://127.0.0.1:8000/
   - View all students in a table format

2. **Add New Student**
   - Click "Add New Student" button
   - Fill in the required fields (Name, Email)
   - Optional: Add phone, course, date, address
   - Click "Add Student"

3. **Edit Student**
   - Click "Edit" button next to any student
   - Modify the information
   - Click "Update Student"

4. **Delete Student**
   - Click "Delete" button next to any student
   - Confirm deletion on the confirmation page

### For Administrators

1. **Access Admin Panel**
   - Go to http://127.0.0.1:8000/admin/
   - Login with your superuser credentials

2. **Manage Students**
   - Click on "Students" section
   - Use search and filter options
   - Add, edit, or delete students directly

3. **User Management**
   - Manage admin users
   - Create new admin accounts
   - Set permissions

## 🔧 Configuration

### Database Configuration
The project uses SQLite by default. To change the database:

1. Edit `config/settings.py`
2. Modify the `DATABASES` configuration
3. Run migrations again

### Static Files
Static files are served from the `static/` directory. For production:

1. Run `python manage.py collectstatic`
2. Configure your web server to serve static files

### Media Files
User-uploaded files (profile pictures) are stored in the `media/` directory.

## 🐛 Troubleshooting

### Common Issues

1. **"No module named 'django'"**
   ```bash
   pip install django
   ```

2. **"Pillow not installed"**
   ```bash
   pip install Pillow
   ```

3. **"Database locked"**
   - Stop the development server
   - Restart the server

4. **"Template not found"**
   - Ensure all template files exist
   - Check template directory structure

5. **"Migration issues"**
   ```bash
   python manage.py makemigrations --empty students
   python manage.py migrate
   ```

### Development Server Issues
- Make sure port 8000 is not in use
- Try different port: `python manage.py runserver 8080`

## 📝 API Endpoints

| URL | Method | Description |
|-----|--------|-------------|
| `/` | GET | Student list page |
| `/add/` | GET/POST | Add new student |
| `/edit/<id>/` | GET/POST | Edit student |
| `/delete/<id>/` | GET/POST | Delete student |
| `/admin/` | GET | Admin panel |

## 🔒 Security Features

- CSRF protection enabled
- Form validation
- Admin authentication
- Secure file uploads
- SQL injection protection

## 🚀 Deployment

### For Production

1. **Set Debug to False**
   ```python
   DEBUG = False
   ```

2. **Configure ALLOWED_HOSTS**
   ```python
   ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
   ```

3. **Use Production Database**
   - PostgreSQL recommended
   - Configure database settings

4. **Set up Static Files**
   ```bash
   python manage.py collectstatic
   ```

5. **Use Production Server**
   - Gunicorn
   - Nginx
   - Apache

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 👨‍💻 Developer

**Student Name**: [Your Name]  
**Roll Number**: [Your Roll Number]  
**Instructor**: Akbar Ali  
**Project**: Student Management System (Django & SQLite)

## 📞 Support

For support or questions:
- Create an issue in the repository
- Contact the developer
- Check the troubleshooting section

---

**Happy Coding! 🎉** 