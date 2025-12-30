# Library Management System - Production Ready

A Flask-based Library Management System with complete Docker containerization, CI/CD with Jenkins, and production-ready deployment configurations.

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Docker & Docker Compose
- Git

### Development Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
python -m pytest -v

# Start development server
python app.py
```

### Docker Deployment
```bash
# Development
docker-compose up -d --build

# Staging
docker-compose -f docker-compose.staging.yml up -d --build

# Production
docker-compose -f docker-compose.prod.yml up -d --build
```

### Automated Deployment Scripts
```bash
# Linux/Mac
chmod +x scripts/*.sh
./scripts/build-deploy.sh dev|staging|prod

# Windows
scripts\build-deploy.bat dev|staging|prod
```

## 🏗️ Jenkins CI/CD Setup

```bash
# Linux/Mac
./scripts/setup-jenkins.sh

# Windows
scripts\setup-jenkins.bat
```

Access Jenkins at http://localhost:8080 (admin/admin123)

## Features

- **Dashboard**: Overview of library statistics
- **Book Management**: Add, view, and search books
- **Member Management**: Register and manage library members
- **Borrowing System**: Issue and return books
- **Search Functionality**: Search books by title, author, or ISBN
- **Responsive Design**: Works on desktop and mobile devices

## Technology Stack

- **Backend**: Python Flask
- **Database**: SQLite
- **Frontend**: HTML, Bootstrap 5, Font Awesome
- **Styling**: Bootstrap CSS Framework

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Navigate to the project directory**:
   ```bash
   cd "C:\Users\Ibrahim Khan\Downloads\Final SSd\final q2"
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv library_env
   ```

3. **Activate the virtual environment**:
   ```bash
   # On Windows
   library_env\Scripts\activate
   
   # On macOS/Linux
   source library_env/bin/activate
   ```

4. **Install required packages**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**:
   ```bash
   python app.py
   ```

6. **Open your web browser and go to**:
   ```
   http://127.0.0.1:5000
   ```

## Usage

### Adding Books
1. Navigate to Books → Add Book
2. Fill in the book details (title and author are required)
3. Click "Add Book" to save

### Adding Members
1. Navigate to Members → Add Member
2. Fill in member details (name and email are required)
3. Click "Add Member" to save

### Borrowing Books
1. Navigate to Transactions → Borrow Book
2. Select a book and member from the dropdowns
3. Click "Borrow Book" to process

### Returning Books
1. Navigate to Transactions → Return Book
2. Click "Return Book" next to the book you want to return
3. The book will be marked as available again

## Database Schema

The application uses SQLite with three main tables:

- **books**: Stores book information (title, author, ISBN, genre, etc.)
- **members**: Stores member information (name, email, phone, address)
- **borrowed_books**: Tracks borrowing transactions

## File Structure

```
final q2/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── library.db            # SQLite database (created automatically)
│
└── templates/            # HTML templates
    ├── base.html         # Base template
    ├── index.html        # Dashboard
    ├── books.html        # Book listing
    ├── add_book.html     # Add book form
    ├── members.html      # Member listing
    ├── add_member.html   # Add member form
    ├── borrow_book.html  # Borrow book form
    └── return_book.html  # Return book interface
```

## Contributing

1. Fork the repository
2. Create a new branch for your feature
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

If you encounter any issues or have questions, please create an issue in the repository.