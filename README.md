# 📦 Delivery Tracking System (Django REST Framework)

A **Delivery Tracking System** built with **Django REST Framework (DRF)**.  
The project is divided into **four main applications**, each handling specific responsibilities:

- **Accounts App** → User authentication & profile management (Drivers).  
- **Drivers App** → Driver dashboard with assigned tasks & delivery updates.  
- **Orders App** → Admin order management (create, assign, track orders).  
- **Tracking ID App** → Public order tracking via unique tracking links.  

---

## 🚀 Features

- Custom **driver authentication system** with **admin approval**.  
- **Driver dashboard** for viewing & updating assigned deliveries.  
- **Order management system** with **email notifications** and **tracking link generation**.  
- **Public tracking endpoint** with **secure expiry system**.  
- **Swagger UI (drf-spectacular)** for API documentation.  

---

## 🛠 Tech Stack

- **Backend**: Django, Django REST Framework  
- **Database**: PostgreSQL / SQLite (development)  
- **Auth**: Custom User Model + JWT  
- **Docs**: drf-spectacular (Swagger UI)  
- **Media Handling**: Image uploads for proof & driver profiles  

---

## 📂 Project Structure
delivery_tracking/  
│── accounts/ # Authentication & driver profiles  
│── drivers/ # Driver dashboard & delivery updates  
│── orders/ # Admin order management  
│── tracking_id/ # Public tracking system  
│── delivery_tracking/ # Main project settings  

---
  
## ⚡ Getting Started  

### 1. Clone the repository 
    git clone https://github.com/Aklabu/DRF-PercelDeliveryTracking.git  

### 2. Change Directory
    cd delivery_tracking  
    
### 3. Create virtual environment
    python -m venv venv

### 4. Activate virtual environment
    source venv/bin/activate # Linux/Mac  
    venv\Scripts\activate # Windows  
    
### 5. Install dependencies
    pip install -r requirements.txt
    
### 6. Run migrations
    python manage.py migrate
    
### 7. Create superuser (Admin)
    python manage.py createsuperuser
    
### 8. Start development server
    python manage.py runserver
    
### 9. Access Admin Panel
    http://127.0.0.1:8000/admin/
