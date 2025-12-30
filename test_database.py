import pytest
import sqlite3
from app import get_db_connection, DATABASE

class TestDatabase:
    """Test database operations and integrity"""
    
    def test_database_initialization(self, client):
        """Test that database tables are created properly"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        
        assert 'books' in tables
        assert 'members' in tables
        assert 'borrowed_books' in tables
        
        conn.close()
    
    def test_book_insertion(self, client, sample_book_data):
        """Test inserting a book into database"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO books (title, author, isbn, genre, publication_year)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            sample_book_data['title'],
            sample_book_data['author'],
            sample_book_data['isbn'],
            sample_book_data['genre'],
            sample_book_data['publication_year']
        ))
        conn.commit()
        
        # Verify insertion
        cursor.execute('SELECT * FROM books WHERE isbn = ?', (sample_book_data['isbn'],))
        book = cursor.fetchone()
        
        assert book is not None
        assert book['title'] == sample_book_data['title']
        assert book['author'] == sample_book_data['author']
        assert book['available'] == 1  # Should be available by default
        
        conn.close()
    
    def test_member_insertion(self, client, sample_member_data):
        """Test inserting a member into database"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO members (name, email, phone, address)
            VALUES (?, ?, ?, ?)
        ''', (
            sample_member_data['name'],
            sample_member_data['email'],
            sample_member_data['phone'],
            sample_member_data['address']
        ))
        conn.commit()
        
        # Verify insertion
        cursor.execute('SELECT * FROM members WHERE email = ?', (sample_member_data['email'],))
        member = cursor.fetchone()
        
        assert member is not None
        assert member['name'] == sample_member_data['name']
        assert member['email'] == sample_member_data['email']
        
        conn.close()
    
    def test_unique_constraints(self, client, sample_book_data, sample_member_data):
        """Test unique constraints on ISBN and email"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insert book first time - should succeed
        cursor.execute('''
            INSERT INTO books (title, author, isbn, genre, publication_year)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            sample_book_data['title'],
            sample_book_data['author'],
            sample_book_data['isbn'],
            sample_book_data['genre'],
            sample_book_data['publication_year']
        ))
        conn.commit()
        
        # Try to insert same ISBN again - should fail
        with pytest.raises(sqlite3.IntegrityError):
            cursor.execute('''
                INSERT INTO books (title, author, isbn, genre, publication_year)
                VALUES (?, ?, ?, ?, ?)
            ''', ('Another Book', 'Another Author', sample_book_data['isbn'], 'Drama', '2024'))
            conn.commit()
        
        # Insert member first time - should succeed
        cursor.execute('''
            INSERT INTO members (name, email, phone, address)
            VALUES (?, ?, ?, ?)
        ''', (
            sample_member_data['name'],
            sample_member_data['email'],
            sample_member_data['phone'],
            sample_member_data['address']
        ))
        conn.commit()
        
        # Try to insert same email again - should fail
        with pytest.raises(sqlite3.IntegrityError):
            cursor.execute('''
                INSERT INTO members (name, email, phone, address)
                VALUES (?, ?, ?, ?)
            ''', ('Jane Doe', sample_member_data['email'], '9876543210', '456 Another Street'))
            conn.commit()
        
        conn.close()
    
    def test_borrow_return_workflow(self, client, sample_book_data, sample_member_data):
        """Test the complete borrow and return workflow"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insert test data
        cursor.execute('''
            INSERT INTO books (title, author, isbn, genre, publication_year)
            VALUES (?, ?, ?, ?, ?)
        ''', (
            sample_book_data['title'],
            sample_book_data['author'],
            sample_book_data['isbn'],
            sample_book_data['genre'],
            sample_book_data['publication_year']
        ))
        
        cursor.execute('''
            INSERT INTO members (name, email, phone, address)
            VALUES (?, ?, ?, ?)
        ''', (
            sample_member_data['name'],
            sample_member_data['email'],
            sample_member_data['phone'],
            sample_member_data['address']
        ))
        conn.commit()
        
        # Get IDs
        book = cursor.execute('SELECT id FROM books WHERE isbn = ?', (sample_book_data['isbn'],)).fetchone()
        member = cursor.execute('SELECT id FROM members WHERE email = ?', (sample_member_data['email'],)).fetchone()
        
        book_id = book['id']
        member_id = member['id']
        
        # Test borrowing
        cursor.execute('''
            INSERT INTO borrowed_books (book_id, member_id)
            VALUES (?, ?)
        ''', (book_id, member_id))
        cursor.execute('UPDATE books SET available = 0 WHERE id = ?', (book_id,))
        conn.commit()
        
        # Verify book is no longer available
        book_status = cursor.execute('SELECT available FROM books WHERE id = ?', (book_id,)).fetchone()
        assert book_status['available'] == 0
        
        # Verify borrow record exists
        borrow_record = cursor.execute('''
            SELECT * FROM borrowed_books WHERE book_id = ? AND member_id = ? AND return_date IS NULL
        ''', (book_id, member_id)).fetchone()
        assert borrow_record is not None
        
        # Test returning
        borrow_id = borrow_record['id']
        cursor.execute('UPDATE borrowed_books SET return_date = CURRENT_TIMESTAMP WHERE id = ?', (borrow_id,))
        cursor.execute('UPDATE books SET available = 1 WHERE id = ?', (book_id,))
        conn.commit()
        
        # Verify book is available again
        book_status = cursor.execute('SELECT available FROM books WHERE id = ?', (book_id,)).fetchone()
        assert book_status['available'] == 1
        
        # Verify return record is updated
        returned_record = cursor.execute('''
            SELECT * FROM borrowed_books WHERE id = ? AND return_date IS NOT NULL
        ''', (borrow_id,)).fetchone()
        assert returned_record is not None
        
        conn.close()