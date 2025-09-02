# 🏠 RealEstate Hub - Smart Property Matching Platform

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.3.2-green.svg)](https://flask.palletsprojects.com/)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3-orange.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg?style=flat)](https://github.com/yourusername/realestate-hub/issues)

<h3>A modern real estate inventory management system that intelligently connects property buyers with sellers</h3>

[Features](#-key-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [API](#-api-endpoints) • [Contributing](#-contributing)

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [Tech Stack](#-tech-stack)
- [System Requirements](#-system-requirements)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [API Endpoints](#-api-endpoints)
- [Database Schema](#-database-schema)
- [Contributing](#-contributing)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Troubleshooting](#-troubleshooting)
- [License](#-license)
- [Contact](#-contact)

## 🌟 Overview

RealEstate Hub is a comprehensive web application designed for real estate agents and brokers in Hyderabad. It streamlines the process of matching property buyers with sellers through an intelligent matching algorithm. The platform allows agents to manage their property listings, track buyer requirements, and automatically find suitable matches based on various criteria.

### 🎯 Problem It Solves

Traditional real estate operations often involve:
- Manual tracking of properties and buyer requirements
- Time-consuming process of matching buyers with suitable properties
- Difficulty in managing large inventories
- Lack of centralized communication between agents

RealEstate Hub addresses these challenges by providing a centralized, automated platform.

## 🚀 Key Features

### Core Functionality
- **🔍 Smart Matching Algorithm**
  - Automatically matches properties with buyer requirements
  - Multi-criteria matching (area, budget, property type, bedrooms)
  - Real-time match notifications

- **📊 Comprehensive Dashboard**
  - Overview of all properties and buyer requests
  - Visual statistics and analytics
  - Quick action buttons

- **🏘️ Property Management**
  - Add, edit, and delete property listings
  - Upload property details with specifications
  - Mark properties as active/inactive/sold

- **👥 Buyer Request Management**
  - Track buyer requirements and preferences
  - Update request status (active/fulfilled)
  - Maintain client contact information

- **🔐 Secure Authentication**
  - User registration and login
  - Password hashing for security
  - Session management

### UI/UX Features
- **📱 Responsive Design** - Works seamlessly on desktop, tablet, and mobile
- **✨ Modern Animations** - Smooth transitions and scroll animations
- **🎨 Premium Interface** - Glass-morphism effects and gradient designs
- **⚡ Real-time Validation** - Instant form feedback
- **🌙 Intuitive Navigation** - User-friendly interface

## 🛠️ Tech Stack

### Backend
|
 Technology 
|
 Purpose 
|
|
------------
|
---------
|
|
 Flask 2.3.2 
|
 Web framework 
|
|
 SQLAlchemy 
|
 ORM for database operations 
|
|
 Flask-Login 
|
 User authentication & session management 
|
|
 Flask-WTF 
|
 Form handling and CSRF protection 
|
|
 Werkzeug 
|
 Password hashing & security 
|

### Frontend
|
 Technology 
|
 Purpose 
|
|
------------
|
---------
|
|
 Bootstrap 5.3 
|
 Responsive CSS framework 
|
|
 JavaScript 
|
 Client-side interactions 
|
|
 Font Awesome 6.4 
|
 Icon library 
|
|
 AOS Library 
|
 Scroll animations 
|
|
 Custom CSS 
|
 Styling and animations 
|

### Database
|
 Technology 
|
 Purpose 
|
|
------------
|
---------
|
|
 SQLite 
|
 Development database 
|
|
 PostgreSQL 
|
 Production database (optional) 
|

## 💻 System Requirements

- **Python**: 3.8 or higher
- **Operating System**: Windows, macOS, or Linux
- **RAM**: Minimum 4GB
- **Storage**: 500MB free space
- **Browser**: Chrome, Firefox, Safari, or Edge (latest versions)

## 📦 Installation

### Step 1: Clone the Repository

bash
git clone https://github.com/yourusername/realestate-hub.git
cd realestate-hub
Step 2: Create Virtual Environment
Windows:

bash
python -m venv venv
venv\Scripts\activate
macOS/Linux:

bash
python3 -m venv venv
source venv/bin/activate
Step 3: Install Dependencies
bash
pip install -r requirements.txt
Step 4: Set Up Database
bash
python setup_database.py
This will:

Create the database
Set up all tables
Add sample data
Create default user accounts
Step 5: Run the Application
bash
python app.py
Step 6: Access the Application
Open your web browser and navigate to:

text
http://localhost:5000
⚙️ Configuration
Environment Variables
Create a .env file in the root directory:

env
# Flask Configuration
SECRET_KEY=your-secret-key-here
FLASK_ENV=development

# Database Configuration
DATABASE_URL=sqlite:///realestate.db

# Optional: Email Configuration
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=True
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
Database Configuration
To use PostgreSQL instead of SQLite:

python
# In config.py
SQLALCHEMY_DATABASE_URI = 'postgresql://username:password@localhost/dbname'
📚 Usage
Default Login Credentials
Account Type	Email	Password
Admin	admin@realestate.com	admin123
Agent	john@example.com	password123
Basic Operations
1. Adding a Property
Login to your account
Navigate to Dashboard
Click "Add Property"
Fill in all required fields:
Property title
Property type (Apartment/Villa/House/Plot)
Listing type (Sale/Rent)
Location/Area
Price
Number of bedrooms and bathrooms
Additional details
Click "Add Property"
2. Adding a Buyer Request
From Dashboard, click "Add Buyer Request"
Enter buyer details:
Client name and contact
Property preferences
Budget range
Required amenities
Submit the form
3. Finding Matches
Go to Dashboard
For any property, click "Find Matches" 🔍
View all matching buyer requests
Click "Contact Agent" to see contact details
4. Managing Listings
Edit: Click the edit icon ✏️ to modify
Delete: Click the trash icon 🗑️ to remove
Toggle Status: Click toggle button to activate/deactivate
📁 Project Structure
text
real-estate-platform/
│
├── 📄 app.py                    # Application entry point
├── 📄 config.py                 # Configuration settings
├── 📄 models.py                 # Database models
├── 📄 forms.py                  # WTForms definitions
├── 📄 requirements.txt          # Python dependencies
├── 📄 setup_database.py         # Database initialization script
│
├── 📂 routes/                   # Application routes
│   ├── 📄 __init__.py
│   ├── 📄 auth.py              # Authentication routes
│   ├── 📄 properties.py        # Property management routes
│   └── 📄 matching.py          # Matching algorithm routes
│
├── 📂 templates/                # HTML templates
│   ├── 📄 base.html            # Base template with navbar
│   ├── 📄 index.html           # Homepage
│   ├── 📄 login.html           # Login page
│   ├── 📄 register.html        # Registration page
│   ├── 📄 dashboard.html       # Main dashboard
│   ├── 📄 add_property.html    # Add property form
│   ├── 📄 add_buyer_request.html  # Add buyer form
│   ├── 📄 property_matches.html   # Property matches page
│   └── 📄 buyer_matches.html      # Buyer matches page
│
├── 📂 static/                   # Static assets
│   ├── 📂 css/
│   │   └── 📄 style.css        # Custom styles
│   └── 📂 js/
│       └── 📄 main.js          # JavaScript functions
│
└── 📂 instance/                 # Instance folder (auto-created)
    └── 📄 realestate.db        # SQLite database file
🔌 API Endpoints
Authentication
Method	Endpoint	Description	Access
GET	/	Homepage	Public
GET	/login	Login page	Public
POST	/login	Process login	Public
GET	/register	Registration page	Public
POST	/register	Process registration	Public
GET	/logout	Logout user	Authenticated
Property Management
Method	Endpoint	Description	Access
GET	/dashboard	View dashboard	Authenticated
GET	/property/add	Add property form	Authenticated
POST	/property/add	Create property	Authenticated
POST	/property/<id>/delete	Delete property	Owner only
POST	/property/<id>/toggle-status	Toggle property status	Owner only
GET	/property/<id>/matches	Find buyer matches	Authenticated
Buyer Requests
Method	Endpoint	Description	Access
GET	/buyer-request/add	Add buyer form	Authenticated
POST	/buyer-request/add	Create buyer request	Authenticated
POST	/buyer-request/<id>/delete	Delete request	Owner only
POST	/buyer-request/<id>/toggle-status	Toggle request status	Owner only
GET	/buyer-request/<id>/matches	Find property matches	Authenticated
🗄️ Database Schema
Agent Table
sql
CREATE TABLE agent (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(200),
    phone VARCHAR(20),
    agency_name VARCHAR(100),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
Property Table
sql
CREATE TABLE property (
    id INTEGER PRIMARY KEY,
    agent_id INTEGER NOT NULL,
    title VARCHAR(200) NOT NULL,
    property_type VARCHAR(50) NOT NULL,
    listing_type VARCHAR(20) NOT NULL,
    area VARCHAR(100) NOT NULL,
    price FLOAT NOT NULL,
    bedrooms INTEGER NOT NULL,
    bathrooms INTEGER NOT NULL,
    square_feet INTEGER,
    amenities TEXT,
    description TEXT,
    address TEXT,
    posted_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'active',
    FOREIGN KEY (agent_id) REFERENCES agent(id)
);
BuyerRequest Table
sql
CREATE TABLE buyer_request (
    id INTEGER PRIMARY KEY,
    agent_id INTEGER NOT NULL,
    client_name VARCHAR(100) NOT NULL,
    client_phone VARCHAR(20),
    property_type VARCHAR(50) NOT NULL,
    area_preference VARCHAR(100) NOT NULL,
    budget_min FLOAT NOT NULL,
    budget_max FLOAT NOT NULL,
    bedrooms_min INTEGER NOT NULL,
    bathrooms_min INTEGER,
    amenities_required TEXT,
    additional_requirements TEXT,
    posted_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(20) DEFAULT 'active',
    FOREIGN KEY (agent_id) REFERENCES agent(id)
);
🤝 Contributing
We welcome contributions! Please follow these steps:

Fork the repository
Create a feature branch
bash
git checkout -b feature/YourFeatureName
Commit your changes
bash
git commit -m 'Add some feature'
Push to the branch
bash
git push origin feature/YourFeatureName
Open a Pull Request
Coding Standards
Follow PEP 8 for Python code
Use meaningful variable and function names
Add comments for complex logic
Write unit tests for new features
