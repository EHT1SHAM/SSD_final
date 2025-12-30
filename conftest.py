import pytest
import tempfile
import os
from app import app, init_db, DATABASE

@pytest.fixture
def client():
    """Create a test client for the Flask application"""
    # Create a temporary database file
    db_fd, temp_db_path = tempfile.mkstemp()
    
    # Store original DATABASE value
    original_database = DATABASE
    
    # Temporarily change the DATABASE path for testing
    app.config['DATABASE'] = temp_db_path
    app.config['TESTING'] = True
    app.config['WTF_CSRF_ENABLED'] = False
    
    # Monkey patch the DATABASE variable in the app module
    import app as app_module
    app_module.DATABASE = temp_db_path
    
    with app.test_client() as client:
        with app.app_context():
            # Initialize test database
            init_db()
        yield client
    
    # Clean up
    os.close(db_fd)
    os.unlink(temp_db_path)
    
    # Restore original DATABASE
    app_module.DATABASE = original_database

@pytest.fixture
def sample_book_data():
    """Sample book data for testing"""
    return {
        'title': 'Test Book',
        'author': 'Test Author',
        'isbn': '1234567890',
        'genre': 'Fiction',
        'publication_year': '2023'
    }

@pytest.fixture
def sample_member_data():
    """Sample member data for testing"""
    return {
        'name': 'John Doe',
        'email': 'john.doe@example.com',
        'phone': '1234567890',
        'address': '123 Test Street'
    }