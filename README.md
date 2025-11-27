# 📚 Library Management System

A modern Django-based Library Management System with GraphQL API and interactive web interface. Built for learning GraphQL concepts and real-world application development.

## 🌟 Features

- **📖 Book Management**: Complete CRUD operations for library books
- **🔍 GraphQL API**: Modern API with queries and mutations
- **🎨 Interactive GraphiQL**: Browser-based GraphQL IDE for testing
- **🌐 Web Interface**: Beautiful, responsive frontend with JavaScript
- **🛡️ Data Validation**: ISBN uniqueness, year validation, availability tracking
- **📊 Real-time Statistics**: Book count, availability status, and more
- **🎯 Search Functionality**: Find books by title, author, or publication year
- **📱 Mobile-Friendly**: Responsive design works on all devices

## 📦 Tech Stack

- **Backend**: Django 5.1+, Python 3.8+
- **API**: GraphQL with Graphene-Django
- **Database**: SQLite (development), PostgreSQL/MySQL (production ready)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Admin**: Django Admin Interface

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Setup

1. **Navigate to project directory:**
```cmd
cd p:\graph\library_project
```

2. **Install dependencies:**
```cmd
pip install Django>=5.1.0 graphene-django>=3.2.0
```

3. **Set up database:**
```cmd
python manage.py makemigrations books
python manage.py makemigrations
python manage.py migrate
```

4. **Create sample data:**
```cmd
python manage.py create_sample_books
```

5. **Run the development server:**
```cmd
python manage.py runserver
```

**Or use the automated setup script:**
```cmd
setup_and_run.bat
```

### 🎯 Access Points

- **📱 Web Interface**: http://127.0.0.1:8000/
- **🔧 GraphQL Playground**: http://127.0.0.1:8000/graphql/
- **⚙️ Django Admin**: http://127.0.0.1:8000/admin/

## 📊 API Documentation

### GraphQL Queries

#### Get All Books
```graphql
query {
  allBooks {
    id
    title
    author
    publishedYear
    isbn
    copiesAvailable
    isAvailable
  }
}
```

#### Get Book by ID
```graphql
query {
  bookById(id: 1) {
    id
    title
    author
    publishedYear
    isbn
    copiesAvailable
    isAvailable
  }
}
```

#### Search Books
```graphql
query {
  searchBooks(title: "Harry", author: "Rowling", year: 1997) {
    id
    title
    author
    publishedYear
    isAvailable
  }
}
```

### GraphQL Mutations

#### Create New Book
```graphql
mutation {
  createBook(
    title: "The Great Gatsby"
    author: "F. Scott Fitzgerald"
    publishedYear: 1925
    isbn: "9780743273565"
    copiesAvailable: 3
  ) {
    book {
      id
      title
      author
    }
    ok
    error
  }
}
```

#### Update Book
```graphql
mutation {
  updateBook(
    id: 1
    title: "Updated Title"
    copiesAvailable: 5
  ) {
    book {
      id
      title
      copiesAvailable
    }
    ok
    error
  }
}
```

#### Delete Book
```graphql
mutation {
  deleteBook(id: 1) {
    ok
    error
  }
}
```

## 🏗️ Project Structure

```
library_project/
├── 📁 library_project/          # Main project configuration
│   ├── __init__.py
│   ├── settings.py              # Django settings with GraphQL config
│   ├── urls.py                  # URL routing (GraphQL endpoint)
│   ├── schema.py               # Main GraphQL schema
│   ├── wsgi.py
│   └── asgi.py
├── 📁 books/                   # Books application
│   ├── models.py               # Book model definition
│   ├── schema.py               # GraphQL queries & mutations
│   ├── views.py                # Django views
│   ├── admin.py                # Django admin configuration
│   ├── urls.py                 # App-specific URLs
│   ├── tests.py                # Unit tests
│   ├── 📁 management/
│   │   └── 📁 commands/
│   │       └── create_sample_books.py  # Sample data command
│   └── 📁 templates/
│       └── 📁 books/
│           └── index.html       # Frontend interface
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── setup_and_run.bat          # Windows setup script
└── README.md                  # This file
```

## 📋 Book Model Schema

| Field | Type | Description | Constraints |
|-------|------|-------------|-------------|
| `id` | Integer | Auto-incrementing primary key | Auto-generated |
| `title` | String | Book title | Max 200 characters |
| `author` | String | Author name | Max 100 characters |
| `published_year` | Integer | Publication year | 1000 ≤ year ≤ current+1 |
| `isbn` | String | International Standard Book Number | 13 characters, unique |
| `copies_available` | Integer | Available copies in library | ≥ 0, default: 1 |
| `created_at` | DateTime | Record creation timestamp | Auto-generated |
| `updated_at` | DateTime | Last update timestamp | Auto-updated |

### Computed Properties
- `is_available`: Boolean indicating if any copies are available

## 🌐 Frontend Features

### Interactive Web Interface
- **📖 Load All Books**: Display complete library collection
- **📚 Create Sample Books**: Add test data with one click
- **🔍 Advanced Search**: Filter by title, author, or publication year
- **📊 Live Statistics**: Real-time book count and availability stats
- **🎨 Modern UI**: Clean, professional design with animations
- **📱 Responsive Design**: Works perfectly on mobile and desktop

### JavaScript GraphQL Client
The frontend demonstrates how to:
- Send GraphQL queries via HTTP POST
- Handle CSRF tokens for Django security
- Parse and display GraphQL responses
- Implement error handling and loading states

## 🧪 Testing

Run the comprehensive test suite:

```cmd
# Run all tests
python manage.py test

# Run specific app tests  
python manage.py test books

# Run with detailed output
python manage.py test --verbosity=2
```

### Test Coverage
- ✅ Model validation and methods
- ✅ GraphQL queries and mutations
- ✅ Django views and URLs
- ✅ Frontend JavaScript functionality

## 🔧 Development Tools

### Django Management Commands

**Create sample books:**
```cmd
python manage.py create_sample_books
```

**Clear existing books and add samples:**
```cmd
python manage.py create_sample_books --clear
```

**Create admin user:**
```cmd
python manage.py createsuperuser
```

### GraphiQL Interface
Visit `http://127.0.0.1:8000/graphql/` for:
- 🎯 Interactive query building
- 📖 Auto-generated API documentation
- ✅ Real-time query validation
- 🔍 Schema exploration

## 🛡️ Security Features

- **🔒 CSRF Protection**: Configured for frontend requests
- **✅ Input Validation**: Server-side validation for all fields
- **🛡️ SQL Injection Prevention**: Django ORM protection
- **🔐 ISBN Uniqueness**: Prevents duplicate book entries
- **📏 Data Constraints**: Year validation and copy count limits

## 🚀 Production Deployment

For production deployment, consider:

1. **Environment Variables**: Move secrets to environment variables
2. **Database**: Use PostgreSQL or MySQL instead of SQLite
3. **Static Files**: Configure proper static file serving
4. **HTTPS**: Enable SSL/TLS encryption
5. **CSRF**: Remove `csrf_exempt` and implement proper CSRF handling
6. **Logging**: Add comprehensive logging
7. **Monitoring**: Implement health checks and monitoring

## 📚 Learning Resources

This project demonstrates:

### GraphQL Concepts
- **Schema Definition**: Types, queries, and mutations
- **Resolvers**: Data fetching logic
- **Variables**: Parameterized queries
- **Error Handling**: Graceful error responses

### Django Integration
- **Models**: ORM and database design
- **Views**: Request handling
- **URLs**: Routing configuration
- **Admin**: Built-in administration interface

### Frontend Integration
- **HTTP Clients**: Making GraphQL requests
- **State Management**: Handling loading and error states
- **Dynamic UI**: Real-time data updates

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🆘 Troubleshooting

### Common Issues

**Database Error: "no such table"**
```cmd
python manage.py makemigrations books
python manage.py migrate
```

**CSRF Error in GraphQL**
- GraphQL endpoint uses `csrf_exempt` for development
- In production, implement proper CSRF token handling

**GraphiQL Not Loading**
- Ensure `graphiql=True` in URL configuration
- Check browser console for JavaScript errors

**Sample Books Not Created**
- Run migrations first: `python manage.py migrate`
- Then create sample books: `python manage.py create_sample_books`

## 📞 Support

For questions, issues, or contributions:
- 📧 Create an issue in the repository
- 💬 Check existing documentation
- 🔍 Review the test suite for examples

---

**Built with ❤️ using Django, GraphQL, and modern web technologies**

**Happy coding! 🚀**