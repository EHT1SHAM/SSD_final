from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Database setup
DATABASE = 'library.db'

def init_db():
    """Initialize the database with required tables"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            isbn TEXT UNIQUE,
            genre TEXT,
            publication_year INTEGER,
            available BOOLEAN DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Members table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            address TEXT,
            membership_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Borrowed books table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS borrowed_books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            book_id INTEGER,
            member_id INTEGER,
            borrow_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            return_date TIMESTAMP,
            FOREIGN KEY (book_id) REFERENCES books (id),
            FOREIGN KEY (member_id) REFERENCES members (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def get_db_connection():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    """Dashboard with library statistics"""
    conn = get_db_connection()
    
    # Get statistics
    total_books = conn.execute('SELECT COUNT(*) as count FROM books').fetchone()['count']
    available_books = conn.execute('SELECT COUNT(*) as count FROM books WHERE available = 1').fetchone()['count']
    total_members = conn.execute('SELECT COUNT(*) as count FROM members').fetchone()['count']
    borrowed_books = conn.execute('SELECT COUNT(*) as count FROM borrowed_books WHERE return_date IS NULL').fetchone()['count']
    
    # Get recent activities
    recent_borrows = conn.execute('''
        SELECT b.title, m.name, bb.borrow_date 
        FROM borrowed_books bb
        JOIN books b ON bb.book_id = b.id
        JOIN members m ON bb.member_id = m.id
        WHERE bb.return_date IS NULL
        ORDER BY bb.borrow_date DESC
        LIMIT 5
    ''').fetchall()
    
    conn.close()
    
    stats = {
        'total_books': total_books,
        'available_books': available_books,
        'total_members': total_members,
        'borrowed_books': borrowed_books
    }
    
    return render_template('index.html', stats=stats, recent_borrows=recent_borrows)

@app.route('/books')
def books():
    """Display all books"""
    conn = get_db_connection()
    search = request.args.get('search', '')
    
    if search:
        books = conn.execute('''
            SELECT * FROM books 
            WHERE title LIKE ? OR author LIKE ? OR isbn LIKE ?
            ORDER BY created_at DESC
        ''', (f'%{search}%', f'%{search}%', f'%{search}%')).fetchall()
    else:
        books = conn.execute('SELECT * FROM books ORDER BY created_at DESC').fetchall()
    
    conn.close()
    return render_template('books.html', books=books, search=search)

@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    """Add a new book"""
    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        isbn = request.form['isbn']
        genre = request.form['genre']
        publication_year = request.form['publication_year']
        
        conn = get_db_connection()
        try:
            conn.execute('''
                INSERT INTO books (title, author, isbn, genre, publication_year)
                VALUES (?, ?, ?, ?, ?)
            ''', (title, author, isbn, genre, publication_year))
            conn.commit()
            flash('Book added successfully!', 'success')
        except sqlite3.IntegrityError:
            flash('Error: ISBN already exists!', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('books'))
    
    return render_template('add_book.html')

@app.route('/members')
def members():
    """Display all members"""
    conn = get_db_connection()
    search = request.args.get('search', '')
    
    if search:
        members = conn.execute('''
            SELECT * FROM members 
            WHERE name LIKE ? OR email LIKE ?
            ORDER BY membership_date DESC
        ''', (f'%{search}%', f'%{search}%')).fetchall()
    else:
        members = conn.execute('SELECT * FROM members ORDER BY membership_date DESC').fetchall()
    
    conn.close()
    return render_template('members.html', members=members, search=search)

@app.route('/add_member', methods=['GET', 'POST'])
def add_member():
    """Add a new member"""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        address = request.form['address']
        
        conn = get_db_connection()
        try:
            conn.execute('''
                INSERT INTO members (name, email, phone, address)
                VALUES (?, ?, ?, ?)
            ''', (name, email, phone, address))
            conn.commit()
            flash('Member added successfully!', 'success')
        except sqlite3.IntegrityError:
            flash('Error: Email already exists!', 'error')
        finally:
            conn.close()
        
        return redirect(url_for('members'))
    
    return render_template('add_member.html')

@app.route('/borrow_book', methods=['GET', 'POST'])
def borrow_book():
    """Borrow a book"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        book_id = request.form['book_id']
        member_id = request.form['member_id']
        
        # Check if book is available
        book = conn.execute('SELECT * FROM books WHERE id = ? AND available = 1', (book_id,)).fetchone()
        if not book:
            flash('Book is not available!', 'error')
            return redirect(url_for('borrow_book'))
        
        # Record the borrow
        conn.execute('''
            INSERT INTO borrowed_books (book_id, member_id)
            VALUES (?, ?)
        ''', (book_id, member_id))
        
        # Update book availability
        conn.execute('UPDATE books SET available = 0 WHERE id = ?', (book_id,))
        
        conn.commit()
        flash('Book borrowed successfully!', 'success')
        conn.close()
        return redirect(url_for('index'))
    
    # Get available books and all members
    available_books = conn.execute('SELECT * FROM books WHERE available = 1 ORDER BY title').fetchall()
    members = conn.execute('SELECT * FROM members ORDER BY name').fetchall()
    
    conn.close()
    return render_template('borrow_book.html', books=available_books, members=members)

@app.route('/return_book', methods=['GET', 'POST'])
def return_book():
    """Return a book"""
    conn = get_db_connection()
    
    if request.method == 'POST':
        borrow_id = request.form['borrow_id']
        
        # Get the borrowed book record
        borrowed_book = conn.execute('''
            SELECT bb.*, b.title, m.name 
            FROM borrowed_books bb
            JOIN books b ON bb.book_id = b.id
            JOIN members m ON bb.member_id = m.id
            WHERE bb.id = ? AND bb.return_date IS NULL
        ''', (borrow_id,)).fetchone()
        
        if borrowed_book:
            # Update return date
            conn.execute('''
                UPDATE borrowed_books 
                SET return_date = CURRENT_TIMESTAMP 
                WHERE id = ?
            ''', (borrow_id,))
            
            # Make book available again
            conn.execute('UPDATE books SET available = 1 WHERE id = ?', (borrowed_book['book_id'],))
            
            conn.commit()
            flash('Book returned successfully!', 'success')
        else:
            flash('Invalid return request!', 'error')
        
        conn.close()
        return redirect(url_for('index'))
    
    # Get all borrowed books (not yet returned)
    borrowed_books = conn.execute('''
        SELECT bb.*, b.title, b.author, m.name, m.email
        FROM borrowed_books bb
        JOIN books b ON bb.book_id = b.id
        JOIN members m ON bb.member_id = m.id
        WHERE bb.return_date IS NULL
        ORDER BY bb.borrow_date DESC
    ''').fetchall()
    
    conn.close()
    return render_template('return_book.html', borrowed_books=borrowed_books)

if __name__ == '__main__':
    # Initialize database on first run
    init_db()
    app.run(debug=True)