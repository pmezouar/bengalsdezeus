<div align="center">

![SVG Banners](https://capsule-render.vercel.app/api?type=rect&height=300&color=0:b36708,50:fda22c,100:b36708&section=header&reversal=false&text=🐾+Chatterie+des+Bengals+de+Zeus+🐾&textBg=false&fontColor=fff&fontSize=40&fontAlign=50&fontAlignY=40&animation=scaleIn&rotate=0&strokeWidth=0&desc=Website+for+cattery&descSize=25&descAlign=50&descAlignY=70)

</div>

---


## Repository Information

- **Name:** bengalsdezeus
- **Description:** Flask web app for cattery 🐾
- **URL:** [https://github.com/pmezouar/bengalsdezeus](https://github.com/pmezouar/bengalsdezeus)

---

## Badges

[![HTML](https://img.shields.io/badge/HTML-5-blue)]() [![CSS](https://img.shields.io/badge/CSS-3-green)]() [![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow)]() [![Python](https://img.shields.io/badge/Python-3.x-orange)]() [![Flask](https://img.shields.io/badge/Flask-3.1.3-brightgreen)]() [![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.1.10-red)]()

---

## Description

The "Chatterie des Bengals de Zeus" project is a web application built with Flask, designed to showcase and manage a Bengal cattery. It provides information about the cattery, the Bengal breed, individual cats (females, males, and kittens), contact details, and a dashboard for administrators to manage the cat database. The application uses SQLAlchemy for database interaction and is styled with CSS and JavaScript for a responsive user experience.

---

## Table of Contents

- [🐾 Chatterie des Bengals de Zeus 🐾](#-chatterie-des-bengals-de-zeus-)
- [Repository Information](#repository-information)
- [Badges](#badges)
- [Description](#description)
- [Table of Contents](#table-of-contents)
- [Screenshot](#screenshot)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [API Reference](#api-reference)
- [Contributing](#-contributing)
- [Let's connect](#lets-connect)
- [License](#license)
- [Important Links](#important-links)
- [Footer](#footer)


---

## Screenshot

<img src="./bengalsdezeus/static/bengalsdezeus/images/screenshot.png" width="500" alt="Screenshot homepage" /> 


---

## Features

- **Breed Information:** Detailed pages about the Bengal cat breed and the specific cattery's breeding practices.
- **Cat Gallery:** Dedicated sections to display female cats, male cats, and kittens with their details.
- **Contact & Location:** Comprehensive contact information, including phone, email, and a map link.
- **User Authentication:** Secure login system for administrators to manage cat data.
- **Admin Dashboard:** Interface for adding, editing, and deleting cat entries.
- **Image Uploads:** Functionality to upload and manage images for each cat.
- **Responsive Design:** The website is designed to be responsive across various devices.
- **SEO Optimized:** Includes meta tags and canonical links for search engine visibility.
- **PWA Ready:** Manifest file included for Progressive Web App capabilities.

---

## Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS, JavaScript
- **Database:** SQLAlchemy (SQLite)
- **Libraries:** Flask-Login, Flask-SQLAlchemy, Flask-WTF, python-dotenv, Pillow, Werkzeug, Jinja2

---

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/pmezouar/bengalsdezeus.git
    cd bengalsdezeus
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate   # On Windows use `venv\Scripts\activate`
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory with the following content:
    ```
    SECRET_KEY=your_secret_key_here
    USER_NAME=your_admin_username
    PASSWORD_HASH=your_hashed_password
    ```
    *Note: You'll need to hash your password before putting it in `PASSWORD_HASH`. You can use tools like `werkzeug.security.generate_password_hash` for this.* 

5.  **Initialize the database:**
    Run the Flask application to create and initialize the database.
    ```bash
    flask init_db
    ```

6.  **Run the development server:**
    ```bash
    python run.py
    ```

    The application will be accessible at `http://127.0.0.1:5000/`.

---

## Usage

This web application serves as a digital showcase for the "Chatterie des Bengals de Zeus" cattery.

**Public Facing Website:**
- **Homepage (`/`):** Introduces the cattery, its location, and highlights the Bengal breed.
- **Cattery Information (`/notre-elevage`):** Provides details about the professional yet familial cattery, including the colors they specialize in and health tests of their breeders.
- **About the Bengal (`/le-bengal`):** Educates visitors about the Bengal cat breed, its origins, and patterns.
- **Cat Galleries (`/nos-femelles`, `/nos-males`, `/nos-chatons`):** Displays available cats with their respective details.
- **Contact (`/contact`):** Offers multiple ways to get in touch, including phone, email, and a physical address with a map link.
- **Legal Notices (`/mentions-legales`):** Contains important legal information about the website and its operation.

**Administrator Dashboard (Requires Login):**
- **Login (`/login`):** Access the administrative panel using the configured username and password.
- **Dashboard (`/dashboard`):** A welcome page for logged-in users.
- **Add New Cat (`/add`):** Form to add new cat entries to the database, including details and image uploads.
- **Cat List (`/dashboard-cats`):** View, edit, or delete existing cat entries.
- **Kitten List (`/dashboard-kittens`):** View, edit, or delete existing kitten entries.
- **Edit Cat (`/edit/<int:cat_id>`):** Modify details and image of an existing cat.
- **Delete Cat (`/delete/<int:cat_id>`):** Remove cat entries from the database.
- **Logout (`/logout`):** Securely end the administrative session.

---

## Project Structure

```
bengalsdezeus/
├── __init__.py         # Application factory and initialization
├── models.py           # Database models (User, Cat, Gender)
├── utils.py            # Utility functions (image handling)
├── views.py            # Flask application routes and logic
├── static/
│   ├── bengalsdezeus/
│   │   ├── css/
│   │   │   ├── index.css
│   │   │   ├── _bengal.css
│   │   │   ├── _breeding.css
│   │   │   ├── _cats.css
│   │   │   ├── _contact.css
│   │   │   ├── _dashboard.css
│   │   │   ├── _error404.css
│   │   │   ├── _footer.css
│   │   │   ├── _forms.css
│   │   │   ├── _header.css
│   │   │   ├── _home.css
│   │   │   ├── _legal.css
│   │   │   ├── _login.css
│   │   │   └── _settings.css
│   │   ├── images/
│   │   │   # ... (various images)
│   │   └── js/
│   │       └── index.js
│   │   └── manifest.webmanifest
├── templates/
│   ├── bengalsdezeus/
│   │   ├── includes/
│   │   │   ├── footer.html
│   │   │   ├── header-dashboard.html
│   │   │   └── header.html
│   │   ├── add.html
│   │   ├── bengal.html
│   │   ├── breeding.html
│   │   ├── contact.html
│   │   ├── csrf-error.html
│   │   ├── dashboard-cats.html
│   │   ├── dashboard-kittens.html
│   │   ├── dashboard.html
│   │   ├── edit.html
│   │   ├── error404.html
│   │   ├── females.html
│   │   ├── index.html
│   │   ├── kittens.html
│   │   ├── layout.html
│   │   ├── legal-notice.html
│   │   ├── login.html
│   │   └── males.html
├── config.py           # Configuration settings
├── app.db              # SQLite database file
├── requirements.txt    # Project dependencies
├── run.py              # Script to run the development server
└── render.yaml         # Render deployment configuration (if applicable)
```

---

## API Reference

This project primarily functions as a web application, and its API endpoints are defined within `bengalsdezeus/views.py`.

**Public Routes:**
- `/`: Homepage
- `/notre-elevage`: Cattery Information
- `/le-bengal`: Bengal Breed Information
- `/nos-femelles`: List of Female Cats
- `/nos-males`: List of Male Cats
- `/nos-chatons`: List of Kittens
- `/contact`: Contact Page
- `/mentions-legales`: Legal Notice

**Authentication Routes:**
- `/login` (GET, POST): User Login
- `/logout` (GET): User Logout

**Dashboard Routes (Admin - Requires Login):**
- `/dashboard`: Admin Dashboard
- `/add` (GET, POST): Add New Cat
- `/delete/<int:cat_id>` (POST): Delete a Cat
- `/edit/<int:cat_id>` (GET, POST): Edit Cat Details
- `/dashboard-cats`: List of All Cats (Admin View)
- `/dashboard-kittens`: List of All Kittens (Admin View)

**Error Handlers:**
- `404`: Not Found Page
- `CSRFError`: CSRF Protection Error Page

---

## Contributing

Contributions are welcome! Please feel free to:

1.  **Fork the repository.**
2.  **Create a new branch** for your feature (`git checkout -b feature/your-feature`).
3.  **Make your changes** and commit them (`git commit -am 'Add some feature'`).
4.  **Push to the branch** (`git push origin feature/your-feature`).
5.  **Submit a new Pull Request.**

*Please ensure your code adheres to the existing style and includes tests where applicable.*

---

## Let's connect!

Would you like to discuss web development, a project, or a professional opportunity? Please feel free to get in touch!

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/pmezouar) [![Email](https://img.shields.io/badge/Email-6A0F2B?style=for-the-badge&logo=gmail&logoColor=white)](mailto:mezouar.priscilla@gmail.com)

---

## License

This project does not specify a license. Please refer to the repository owner for licensing details.

---

## Important Links

- **Live Demo:** [https://bengalsdezeus.onrender.com/](https://bengalsdezeus.fr/)
- **Repository:** [https://github.com/pmezouar/bengalsdezeus](https://github.com/pmezouar/bengalsdezeus)
- **Author/Webmaster:** [pmezouar](https://github.com/pmezouar)


---

## Footer


©2026 • [Bengals de Zeus](https://github.com/pmezouar/bengalsdezeus) • All rights reserved.

✨ Star, Fork, and Contribute to this project! ✨

---

<div align="center">

*Thank you for your visit, and see you soon!* 😊

</div>


