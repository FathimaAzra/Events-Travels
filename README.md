# Events and Travels

## Project Overview

**Events and Travels** is a web-based application developed using Django and MySQL. The system provides a platform for managing event-related and travel-related information through a web application.

The project includes functionality for managing events, tour packages, vehicles, taxi services, gallery content, customer reviews, bookings, and website information.

The application provides administrative access for managing website content and related information.

## Features and Modules

The project includes the following modules and functionalities:

- **Admin Management:** Administrative login and management of website information.
- **Events Management:** Management of event-related information.
- **Tour Packages:** Management of travel packages.
- **Vehicle Management:** Information related to available vehicles.
- **Taxi Services:** Management of taxi-related information.
- **Gallery:** Display and management of gallery images.
- **Reviews:** Management of customer reviews.
- **About Us:** Management of website information.
- **Bookings:** Storage and management of booking-related information.

*Note: The availability and exact functionality of individual modules depend on their implementation in the project.*

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Django | Python web framework |
| MySQL | Relational database |
| HTML | Web page structure |
| CSS | Styling |
| JavaScript | Client-side functionality |
| Bootstrap | Responsive interface, where used |

## Project Structure

The main Django project is named `event`, and the application is named `eventapp`.

```text
Events and Travels/
│
├── event/
│   ├── manage.py
│   ├── event/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   └── eventapp/
│       ├── migrations/
│       ├── templates/
│       ├── static/
│       ├── models.py
│       ├── views.py
│       ├── urls.py
│       └── admin.py
│
└── README.md
```

*The structure above shows the main Django components. Additional folders and files may exist in the actual project.*

## Database Configuration

The project uses **MySQL** as its database management system.

Database name:

```text
eventandtravels
```

### Creating the Database

1. Open MySQL Workbench.
2. Connect to your local MySQL server.
3. Execute the following SQL command:

```sql
CREATE DATABASE eventandtravels;
```

4. Open the Django project's `settings.py` file.
5. Configure the database connection with your local MySQL credentials.

Example configuration:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'eventandtravels',
        'USER': 'root',
        'PASSWORD': 'your_mysql_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

Replace `your_mysql_password` with your own MySQL password.

## Installation and Setup

Follow these steps to run the project on a local Windows system.

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### 2. Install MySQL

Install MySQL Server and MySQL Workbench.

Official website:

https://dev.mysql.com/downloads/

### 3. Clone the Repository

```bash
[git clone YOUR_GITHUB_REPOSITORY_URL](https://github.com/FathimaAzra/Events-Travels.git)
```

Move into the project directory:

```bash
cd event
```

### 4. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment:

```bash
venv\Scripts\activate
```

### 5. Install Required Packages

Install Django and the MySQL database driver:

```bash
pip install django mysqlclient
```

If the project contains a `requirements.txt` file, install its listed dependencies using:

```bash
pip install -r requirements.txt
```

### 6. Configure the Database

Create the `eventandtravels` database in MySQL and update the database credentials in `settings.py`.

### 7. Apply Database Migrations

Run:

```bash
python manage.py makemigrations
```

Then:

```bash
python manage.py migrate
```

These commands create the required database tables.

### 8. Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The application will run locally at:

http://127.0.0.1:8000/

## Application URLs

The project uses the following URL patterns:

| Page | URL |
|---|---|
| Django Admin | http://127.0.0.1:8000/admins/ |
| Application Routes | http://127.0.0.1:8000/eventapp/ |
| Admin Login Page | http://127.0.0.1:8000/eventapp/adminlogin_get/ |

The application routes are defined in the `eventapp/urls.py` file.

**Note:** The `/eventapp/` path is a URL prefix, not necessarily a default homepage. Individual pages are accessed through their defined routes.

## Running the Project

To run the application:

1. Start the MySQL server.
2. Open the project folder in the terminal.
3. Activate the virtual environment.
4. Make sure the database configuration is correct.
5. Run the Django server:

```bash
python manage.py runserver
```

6. Open the application using the local development URL:

http://127.0.0.1:8000/

## Conclusion

Events and Travels is a Django-based web application that combines event and travel-related management functionalities with a MySQL database. It provides a web-based platform for managing relevant information and booking-related records through its application modules.

