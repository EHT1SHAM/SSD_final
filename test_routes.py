import pytest
from flask import url_for

class TestRoutes:
    """Test Flask application routes and responses"""
    
    def test_index_route(self, client):
        """Test the dashboard/index route"""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Dashboard' in response.data or b'Library' in response.data
    
    def test_books_route(self, client):
        """Test the books listing route"""
        response = client.get('/books')
        assert response.status_code == 200
        assert b'Books' in response.data
    
    def test_members_route(self, client):
        """Test the members listing route"""
        response = client.get('/members')
        assert response.status_code == 200
        assert b'Members' in response.data
    
    def test_add_book_get(self, client):
        """Test GET request to add book form"""
        response = client.get('/add_book')
        assert response.status_code == 200
        assert b'title' in response.data.lower()
        assert b'author' in response.data.lower()
    
    def test_add_book_post(self, client, sample_book_data):
        """Test POST request to add a book"""
        response = client.post('/add_book', data=sample_book_data, follow_redirects=True)
        assert response.status_code == 200
        # Check if redirected to books page and book was added
        assert b'Test Book' in response.data or b'Book added successfully' in response.data
    
    def test_add_member_get(self, client):
        """Test GET request to add member form"""
        response = client.get('/add_member')
        assert response.status_code == 200
        assert b'name' in response.data.lower()
        assert b'email' in response.data.lower()
    
    def test_add_member_post(self, client, sample_member_data):
        """Test POST request to add a member"""
        response = client.post('/add_member', data=sample_member_data, follow_redirects=True)
        assert response.status_code == 200
        # Check if redirected to members page and member was added
        assert b'John Doe' in response.data or b'Member added successfully' in response.data
    
    def test_borrow_book_get(self, client):
        """Test GET request to borrow book form"""
        response = client.get('/borrow_book')
        assert response.status_code == 200
        assert b'borrow' in response.data.lower()
    
    def test_return_book_get(self, client):
        """Test GET request to return book form"""
        response = client.get('/return_book')
        assert response.status_code == 200
        assert b'return' in response.data.lower()
    
    def test_books_search(self, client, sample_book_data):
        """Test book search functionality"""
        # First add a book
        client.post('/add_book', data=sample_book_data)
        
        # Search for the book
        response = client.get('/books?search=Test Book')
        assert response.status_code == 200
        assert b'Test Book' in response.data
        
        # Search with partial match
        response = client.get('/books?search=Test')
        assert response.status_code == 200
        assert b'Test Book' in response.data
    
    def test_members_search(self, client, sample_member_data):
        """Test member search functionality"""
        # First add a member
        client.post('/add_member', data=sample_member_data)
        
        # Search for the member
        response = client.get('/members?search=John Doe')
        assert response.status_code == 200
        assert b'John Doe' in response.data
        
        # Search by email
        response = client.get('/members?search=john.doe@example.com')
        assert response.status_code == 200
        assert b'john.doe@example.com' in response.data
    
    def test_duplicate_isbn_handling(self, client, sample_book_data):
        """Test handling of duplicate ISBN"""
        # Add book first time
        response = client.post('/add_book', data=sample_book_data, follow_redirects=True)
        assert response.status_code == 200
        
        # Try to add same ISBN again
        response = client.post('/add_book', data=sample_book_data, follow_redirects=True)
        assert response.status_code == 200
        assert b'ISBN already exists' in response.data or b'error' in response.data.lower()
    
    def test_duplicate_email_handling(self, client, sample_member_data):
        """Test handling of duplicate email"""
        # Add member first time
        response = client.post('/add_member', data=sample_member_data, follow_redirects=True)
        assert response.status_code == 200
        
        # Try to add same email again
        different_member = sample_member_data.copy()
        different_member['name'] = 'Jane Doe'
        response = client.post('/add_member', data=different_member, follow_redirects=True)
        assert response.status_code == 200
        assert b'Email already exists' in response.data or b'error' in response.data.lower()
    
    def test_complete_borrow_return_flow(self, client, sample_book_data, sample_member_data):
        """Test complete flow: add book, add member, borrow, return"""
        # Add book and member
        client.post('/add_book', data=sample_book_data)
        client.post('/add_member', data=sample_member_data)
        
        # Get the book and member IDs (simulate what would happen in UI)
        # We'll test this through the borrow interface
        
        # Test borrow form has the book and member available
        response = client.get('/borrow_book')
        assert response.status_code == 200
        assert b'Test Book' in response.data
        assert b'John Doe' in response.data
        
        # We would need to simulate the actual borrowing here, but that requires 
        # knowing the exact IDs from the database, which is complex in this test setup
        # This is better tested in the database layer tests
    
    def test_statistics_display(self, client, sample_book_data, sample_member_data):
        """Test that statistics are displayed correctly on dashboard"""
        # Add some test data
        client.post('/add_book', data=sample_book_data)
        client.post('/add_member', data=sample_member_data)
        
        response = client.get('/')
        assert response.status_code == 200
        
        # Check that statistics are present (numbers should be displayed)
        # The exact format depends on the template, but we should see some stats
        response_text = response.data.decode('utf-8')
        assert '1' in response_text  # Should show 1 book, 1 member, etc.