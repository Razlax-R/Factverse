# 🌍 FactVerse

## About the Project

FactVerse is a Django-based educational blog that provides users with interesting and informative facts from various categories, including Science, Nature, Space, Technology, History, and the Human Body. The project is designed with a clean, responsive interface to make learning engaging and accessible on both desktop and mobile devices.

## How It Works

- The homepage displays a collection of fact cards with an image, title, short description, and category.
- Users can click **Read More** to view the complete fact on a dedicated detail page.
- Each detail page includes:
  - Fact title
  - Category
  - Published date
  - Featured image
  - Complete description
  - Related facts for further reading
- The **About** page introduces the purpose and mission of FactVerse.
- The **Contact** page allows users to send feedback, suggest new facts, report incorrect information, or request new topics.
- The Django Admin Panel enables administrators to manage posts, categories, and website content without modifying the code.

## Technologies Used

### Backend
- Python
- Django

### Frontend
- HTML5
- CSS3
- Bootstrap 5

### Database
- SQLite

### Other Tools
- Git & GitHub
- Bootstrap Icons

## Key Features

- 📚 Category-based fact organization
- 📖 Individual detail page for every fact
- 🌟 Related facts section
- 📬 Contact form for user feedback
- 📱 Fully responsive design
- ⚡ Django Admin for content management
- 🎨 Modern and clean user interface

## Installation

Clone the repository:

```bash
git clone https://github.com/Razlax-R/Factverse.git
```

Activate the environment:

```bash
env\Scripts\activate
```

Navigate to the project folder:

```bash
cd myapp
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Run the development server:

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

## Future Enhancements

- User authentication
- Search functionality
- Dark mode
- Comments section
- Bookmark favorite facts
- PostgreSQL integration
- REST API support
