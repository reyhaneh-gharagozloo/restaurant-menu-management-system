# 🍽️ Restaurant Menu Management System

A web-based **Restaurant Menu Management System** developed with **Python, Flask, MySQL, HTML, and CSS**.

This project provides a public restaurant menu along with an admin panel for managing food items, categories, images, prices, and availability.

> 🎓 This project was created for learning and practicing Python, Flask, MySQL, and web development.

## ✨ Features

### 🌐 Public Website

- 🏠 Restaurant homepage
- 🗂️ Display food categories
- 🍽️ Display available food items
- 🔎 Filter foods by category
- 🖼️ Display food images
- 💰 Display food prices
- 📋 Display food descriptions
- 📦 Display food availability status

### 🔐 Admin Panel

- 🔑 Admin login
- 🔒 Secure password hashing
- 👤 Session-based authentication
- 📊 Admin dashboard
- ➕ Add new food
- ✏️ Edit food information
- 🗑️ Delete food
- 📋 View all food items
- 🖼️ Upload food images
- 🗂️ Assign foods to categories
- 📦 Change food availability status
- 💬 Flash messages for successful and failed operations

## 🧠 Concepts Practiced

This project helped me practice:

- Python
- Flask
- MySQL
- Database design
- CRUD operations
- SQL queries
- HTML and CSS
- Jinja2 templates
- Flask sessions
- Password hashing
- File uploads
- Image validation
- Form handling
- URL routing
- Foreign keys and table relationships

## 🗄️ Database

The project uses **MySQL** with three main tables:

- `admin`
- `category`
- `food`

The `food` table is connected to the `category` table using a foreign key.

The database structure is created through the `DDL.py` file, while database operations are organized into separate files.

## 🔐 Admin Authentication

The admin panel uses username and password authentication.

Passwords are stored using **Werkzeug password hashing** instead of plain text.

Flask sessions are used to keep the administrator logged in while accessing protected admin pages.

## 📁 Project Structure

```text
Restaurant/
│
├── app.py
├── DDL.py
├── DML.py
├── DQL.py
├── config.py
├── texts.py
├── project.log
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── menu.html
│   │
│   └── admin/
│       ├── base_admin.html
│       ├── login.html
│       ├── dashboard.html
│       ├── add_food.html
│       ├── manage_foods.html
│       └── edit_food.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── admin.css
│   │
│   └── images/
│       ├── categories/
│       └── products/
│
└── README.md
```

## ⚙️ Configuration

Database connection information is loaded from environment variables.

Sensitive information such as database credentials should not be stored directly in the source code.

## ▶️ How to Run

Make sure Python and MySQL are installed on your system.

Install the required packages:

```bash
pip install -r requirements.txt
```

Set the required database environment variables.

Then create the database and tables by running:

```bash
python DDL.py
```

Finally, run the Flask application:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

## 🛠️ Technologies

- **Python**
- **Flask**
- **MySQL**
- **mysql-connector-python**
- **HTML**
- **CSS**
- **Jinja2**
- **Werkzeug**



## 📌 Project Status

The project is currently under development.

More restaurant management features and improvements may be added in future versions.

## 👩🏻‍💻 Author

**Reyhaneh Gharagozloo**

Computer Science Student

This project is part of my journey in learning Python, Flask, MySQL, and web development.

---

⭐ If you find this project interesting, feel free to explore the code and follow my progress as I continue learning and building with Python.

