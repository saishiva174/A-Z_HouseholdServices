# Household-Services-App

## 📌 Project Overview

The **Household Services ** is a web-based application designed to connect customers with service professionals for various household tasks. This version implements core features such as user management, service management, and request handling, with a simple and clean architecture suitable for learning and development.

---

## ✅ Features

- **Role-Based Access**  
  - **Admin**: Manage users, services, and oversee requests  
  - **Service Professionals**: View and manage assigned requests  
  - **Customers**: Search for services, place requests, and track status

- **Service Management**  
  - Add, edit, and delete household services  
  - Assign professionals to service categories

- **Request Handling**  
  - Customers can book services  
  - Professionals can accept or reject requests  
  - Admin monitors request statuses

- **Authentication**  
  - Basic login and session management for different roles

---

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: Jinja2 Templates, HTML, CSS, JavaScript
- **Database**: SQLite

---

## ⚙️ Setup Instructions

1. **Clone the Repository**

   ```bash
   git clone https://github.com/saishiva174/A-Z_HouseholdServices.git
   cd A-Z_HouseholdServices
2. **Create a Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate 

3. **Install Dependencies**

  pip install -r requirements.txt

4. **Run the Application**
    ```bash
    python app.py

5.   **Open in Browser**
     Visit http://127.0.0.1:5000



use the following credentials for testing

User Type   Username    Password    Priority
Admin   saishiva    sai123   1
Professional 1 (Verified)   sai   sai   2
Professional 2 (Verified)   shiva   shiva   2
Customer 1    vinay    shiva    3
Customer 2    vamsi   vamsi   3

