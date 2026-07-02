# Mini Social Media Platform

A modern, full-featured social media web application built with **Django**, **Bootstrap 5**, and **SQLite**. Created as a **Code Alpha Internship** submission.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![Django](https://img.shields.io/badge/Django-5.x-green)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Project Description

**MiniSocial** is a production-quality social media platform where users can register, create profiles, share posts with images, like and comment on content, follow other users, and search across the platform. The UI features a modern dark theme with glassmorphism effects, gradient accents, and smooth animations inspired by Instagram, Facebook, and LinkedIn.

---

## Features

### Authentication
- User Registration with password validation
- Login / Logout with session management
- Secure CSRF-protected forms

### User Profiles
- Profile picture, bio, email, and join date
- Followers / Following counts and lists
- Total posts count
- Edit profile and view other users' profiles

### Posts
- Create, edit, and delete posts
- Upload images with validation
- Responsive card-based feed (newest first)

### Comments
- Add and delete own comments
- View all comments with count

### Like System
- Like / Unlike posts with AJAX animation
- Duplicate like prevention

### Follow System
- Follow / Unfollow users
- Followers and following lists
- Cannot follow yourself

### Search
- Search users by username or email
- Search posts by content or author

### UI/UX
- Glassmorphism design with gradient accents
- Responsive layout (desktop, tablet, mobile)
- Sticky navbar, hero section, toast notifications
- Loading animation and hover effects

---

## Screenshots

> Add screenshots of your running application here after deployment.

| Home Feed | Profile Page | Create Post |
|-----------|-------------|-------------|
| _Screenshot_ | _Screenshot_ | _Screenshot_ |

---

## Installation

### Prerequisites
- Python 3.11 or higher
- pip (Python package manager)

### 1. Clone or navigate to the project

```bash
cd MiniSocialMedia
```

### 2. Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser (optional, for admin panel)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Visit **http://127.0.0.1:8000/** in your browser.

---

## Admin Panel

Access the Django admin at **http://127.0.0.1:8000/admin/** using your superuser credentials. All models (Profile, Follow, Post, Comment, Like) are registered with filters, search, and ordering.

---

## Folder Structure

```
MiniSocialMedia/
├── manage.py
├── requirements.txt
├── README.md
├── db.sqlite3
├── media/
│   ├── profile_pics/
│   └── post_images/
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── profile.html
│   ├── edit_profile.html
│   ├── create_post.html
│   ├── edit_post.html
│   ├── search.html
│   ├── followers_list.html
│   ├── navbar.html
│   └── footer.html
├── users/
│   ├── models.py      # Profile, Follow
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── admin.py
│   ├── signals.py
│   └── apps.py
├── posts/
│   ├── models.py      # Post, Comment, Like
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   └── admin.py
└── socialmedia/
    ├── settings.py
    ├── urls.py
    ├── wsgi.py
    └── asgi.py
```

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python, Django 5.x |
| Frontend | HTML5, CSS3, JavaScript (ES6) |
| UI Framework | Bootstrap 5 |
| Database | SQLite |
| Icons | Bootstrap Icons |
| Fonts | Google Fonts (Poppins) |
| Media Storage | Django Media Folder |

---

## Security

- CSRF protection on all forms
- `@login_required` decorators on protected views
- Password validation (Django built-in validators)
- Image type and size validation
- Users can only edit/delete their own posts and comments

---

## Author

Built for the **Code Alpha Internship** program.

---

## License

This project is open source and available under the MIT License.
