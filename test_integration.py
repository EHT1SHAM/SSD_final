import pytest
import sqlite3
from app import app, init_db, get_db_connection

class TestAppIntegration:
    """Integration tests for the complete application"""
    
    def test_app_config_testing_mode(self, client):
        """Test that app is properly configured for testing"""
        assert app.config['TESTING'] is True
    
    def test_database_connection(self, client):
        """Test database connection functionality"""
        conn = get_db_connection()
        assert conn is not None
        
        # Test that we can execute a simple query
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        assert result[0] == 1
        
        conn.close()
    
    def test_app_initialization(self, client):
        """Test that app initializes properly with all required components"""
        # Test that Flask app is created
        assert app is not None
        assert app.secret_key is not None
        
        # Test that database is initialized
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check all required tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = {row[0] for row in cursor.fetchall()}
        
        required_tables = {'books', 'members', 'borrowed_books'}
        assert required_tables.issubset(tables)
        
        conn.close()
    
    def test_full_library_workflow(self, client):
        """Test a complete library management workflow"""
        # Step 1: Add a book
        book_data = {
            'title': 'Integration Test Book',
            'author': 'Test Author',
            'isbn': '9999999999',
            'genre': 'Test',
            'publication_year': '2023'
        }
        response = client.post('/add_book', data=book_data, follow_redirects=True)
        assert response.status_code == 200
        
        # Step 2: Add a member
        member_data = {
            'name': 'Integration Test Member',
            'email': 'integration@test.com',
            'phone': '5555555555',
            'address': '123 Integration St'
        }
        response = client.post('/add_member', data=member_data, follow_redirects=True)
        assert response.status_code == 200
        
        # Step 3: Verify data was added by checking the listings
        response = client.get('/books')
        assert b'Integration Test Book' in response.data
        
        response = client.get('/members')
        assert b'Integration Test Member' in response.data
        
        # Step 4: Check dashboard statistics
        response = client.get('/')
        assert response.status_code == 200
        
        # Step 5: Verify book search works
        response = client.get('/books?search=Integration')
        assert b'Integration Test Book' in response.data
        
        # Step 6: Verify member search works  
        response = client.get('/members?search=integration@test.com')
        assert b'integration@test.com' in response.data
    
    def test_error_handling(self, client):
        """Test application error handling"""
        # Test adding book with missing required fields
        incomplete_book = {
            'title': '',  # Empty title
            'author': 'Test Author',
            'isbn': '1111111111',
            'genre': 'Test',
            'publication_year': '2023'
        }
        response = client.post('/add_book', data=incomplete_book, follow_redirects=True)
        # Should handle gracefully (might redirect back to form or show error)
        assert response.status_code == 200
        
        # Test adding member with invalid email format (basic test)
        # Note: This depends on frontend validation or backend validation
        invalid_member = {
            'name': 'Test User',
            'email': 'invalid-email',
            'phone': '1234567890',
            'address': '123 Test St'
        }
        response = client.post('/add_member', data=invalid_member, follow_redirects=True)
        # Should handle gracefully
        assert response.status_code == 200
    
    def test_database_integrity_after_operations(self, client):
        """Test database maintains integrity after various operations"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Add test data
        cursor.execute('''
            INSERT INTO books (title, author, isbn, genre, publication_year)
            VALUES (?, ?, ?, ?, ?)
        ''', ('DB Test Book', 'DB Author', '8888888888', 'Test', '2023'))
        
        cursor.execute('''
            INSERT INTO members (name, email, phone, address)
            VALUES (?, ?, ?, ?)
        ''', ('DB Test Member', 'dbtest@example.com', '9999999999', '456 DB St'))
        
        conn.commit()
        
        # Get IDs for testing relationships
        book = cursor.execute('SELECT id FROM books WHERE isbn = ?', ('8888888888',)).fetchone()
        member = cursor.execute('SELECT id FROM members WHERE email = ?', ('dbtest@example.com',)).fetchone()
        
        book_id = book['id']
        member_id = member['id']
        
        # Test foreign key relationships work
        cursor.execute('''
            INSERT INTO borrowed_books (book_id, member_id)
            VALUES (?, ?)
        ''', (book_id, member_id))
        conn.commit()
        
        # Verify the relationship
        result = cursor.execute('''
            SELECT bb.*, b.title, m.name 
            FROM borrowed_books bb
            JOIN books b ON bb.book_id = b.id
            JOIN members m ON bb.member_id = m.id
            WHERE bb.book_id = ? AND bb.member_id = ?
        ''', (book_id, member_id)).fetchone()
        
        assert result is not None
        assert result['title'] == 'DB Test Book'
        assert result['name'] == 'DB Test Member'
        
        conn.close()
    
    def test_template_rendering(self, client):
        """Test that all templates render without errors"""
        routes_to_test = ['/', '/books', '/members', '/add_book', '/add_member', '/borrow_book', '/return_book']
        
        for route in routes_to_test:
            response = client.get(route)
            assert response.status_code == 200
            # Check that HTML is returned
            assert response.content_type.startswith('text/html')
            # Check for basic HTML structure
            assert b'<html' in response.data or b'<!DOCTYPE' in response.data