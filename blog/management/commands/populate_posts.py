from blog.models import Post, Category
from django.core.management.base import BaseCommand
from typing import Any 
import random



   

class Command(BaseCommand):
   help = "This command insterts post data"

   def handle(self, *args: Any , **options: Any ):
    
      #deleting existing data

       Post.objects.all().delete()
       
           
       titles=[
     "Getting Started with Django",
    "Understanding Django Views",
    "Working with Django Templates",
    "Mastering URL Routing",
    "Introduction to Python Programming",
    "Building Dynamic Websites",
    "Connecting Django with MySQL",
    "Top Python Tips for Beginners",
    "Understanding Machine Learning",
    "Creating a Student Management System",
    "How APIs Work",
    "Introduction to Data Science",
    "Building a Blog Website",
    "Learn HTML CSS and JavaScript",
    "The Future of Artificial Intelligence",
    "Why Django is Popular",
    "Creating Interactive Web Pages",
    "Python for Data Analysis",
    "Beginner Guide to Web Development",
    "How Databases Store Information"
]

       contents = [
    "Django is a powerful Python web framework that helps developers build secure and scalable web applications quickly. In this post, you will learn how to install Django, create your first project, understand the folder structure, and run your first development server.",

    "Views are one of the most important concepts in Django. They receive user requests, process business logic, interact with databases if necessary, and return responses. This post explains function-based views and their role in web applications.",

    "Templates help developers separate application logic from presentation logic. Learn how to create reusable HTML pages, pass dynamic data from views, and use Django template tags for displaying information.",

    "URL routing acts like a traffic controller in Django applications. Learn how URL patterns connect user requests with specific views and understand how dynamic URLs work.",

    "Python is a beginner-friendly programming language widely used in web development, automation, data science, and artificial intelligence. This guide introduces variables, loops, functions, and essential concepts.",

    "Modern websites require dynamic content that changes according to user actions. Learn how Django can help create interactive applications with forms, user authentication, and database integration.",

    "MySQL is one of the most popular relational database systems. Learn how to configure Django with MySQL, perform migrations, and store application data efficiently.",

    "Small improvements in coding practices can save a lot of development time. Explore useful Python tips such as list comprehensions, dictionary methods, and shortcuts that improve productivity.",

    "Machine learning enables systems to learn patterns from data and make predictions. This article introduces supervised learning, unsupervised learning, and practical applications.",

    "Student management systems simplify handling student information such as attendance, grades, and profiles. Learn how Django models, forms, and templates can be combined to create such systems.",

    "APIs allow applications to communicate and exchange data with each other. This guide explains how requests and responses work and why APIs are important in modern software development.",

    "Data science combines statistics, programming, and domain knowledge to extract meaningful insights from data. Learn basic concepts and the tools commonly used by data scientists.",

    "A blog website is an excellent beginner project because it introduces models, views, templates, and CRUD operations. Learn how to create, edit, and manage blog posts.",

    "HTML structures web pages, CSS styles them, and JavaScript adds interactivity. Together they form the foundation of modern web development.",

    "Artificial intelligence is transforming industries through automation and intelligent decision-making. Explore common applications such as recommendation systems, chatbots, and image recognition.",

    "Django is popular because it follows the batteries-included approach, offering authentication, ORM support, security features, and an admin panel out of the box.",

    "Interactive web pages improve user experience through animations, dynamic content updates, and responsive design techniques.",

    "Python provides libraries such as pandas, NumPy, and Matplotlib that make data analysis easier. Learn how these tools help process and visualize information.",

    "Starting web development may feel overwhelming at first, but learning concepts step by step makes the journey easier. This article provides a beginner roadmap.",

    "Databases organize and store information efficiently. Learn about tables, rows, columns, relationships, and how databases are used in real-world applications."
]

       img_urls= [
   "https://picsum.photos/id/1/800/400",
    "https://picsum.photos/id/2/800/400",
    "https://picsum.photos/id/3/800/400",
    "https://picsum.photos/id/4/800/400",
    "https://picsum.photos/id/5/800/400",
    "https://picsum.photos/id/6/800/400",
    "https://picsum.photos/id/7/800/400",
    "https://picsum.photos/id/8/800/400",
    "https://picsum.photos/id/9/800/400",
    "https://picsum.photos/id/10/800/400",
    "https://picsum.photos/id/11/800/400",
    "https://picsum.photos/id/12/800/400",
    "https://picsum.photos/id/13/800/400",
    "https://picsum.photos/id/14/800/400",
    "https://picsum.photos/id/15/800/400",
    "https://picsum.photos/id/16/800/400",
    "https://picsum.photos/id/17/800/400",
    "https://picsum.photos/id/18/800/400",
    "https://picsum.photos/id/19/800/400",
    "https://picsum.photos/id/20/800/400",

] 
       
       categories= Category.objects.all()
       for title, content , img_url in zip(titles,contents,img_urls):
           category=random.choice(categories)
           Post.objects.create(title=title, content=content , img_url=img_url, category=category)
 
           self.stdout.write(self.style.SUCCESS("Completetd insreting data!"))

  
