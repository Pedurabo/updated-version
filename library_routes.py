from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from database import db
from models.library import Book, Member, Loan, LibrarySettings
from datetime import datetime, timedelta
import json

library_bp = Blueprint('library', __name__)

# Library Dashboard
@library_bp.route('/dashboard')
@login_required
def dashboard():
    # Get library statistics
    total_books = Book.query.count()
    total_members = Member.query.count()
    active_loans = Loan.query.filter_by(status='active').count()
    overdue_loans = Loan.query.filter(Loan.status == 'active', Loan.due_date < datetime.utcnow()).count()
    
    # Get recent activities
    recent_loans = Loan.query.order_by(Loan.created_at.desc()).limit(5).all()
    recent_books = Book.query.order_by(Book.created_at.desc()).limit(5).all()
    
    # Get data for modals
    books = Book.query.filter(Book.available_copies > 0).all()
    members = Member.query.filter(Member.status == 'active').all()
    
    stats = {
        'total_books': total_books,
        'total_members': total_members,
        'active_loans': active_loans,
        'overdue_loans': overdue_loans
    }
    
    return render_template('library_dashboard.html', 
                         stats=stats, 
                         recent_loans=recent_loans,
                         recent_books=recent_books,
                         books=books,
                         members=members)

# Book Management
@library_bp.route('/books')
@login_required
def books():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Book.query
    if search:
        query = query.filter(
            (Book.title.contains(search)) |
            (Book.author.contains(search)) |
            (Book.isbn.contains(search))
        )
    
    books = query.paginate(page=page, per_page=20, error_out=False)
    return render_template('library_books.html', books=books, search=search)

@library_bp.route('/books/add', methods=['GET', 'POST'])
@login_required
def add_book():
    if request.method == 'POST':
        try:
            book = Book(
                isbn=request.form['isbn'],
                title=request.form['title'],
                author=request.form['author'],
                publisher=request.form.get('publisher'),
                publication_year=request.form.get('publication_year', type=int),
                genre=request.form.get('genre'),
                description=request.form.get('description'),
                total_copies=request.form.get('total_copies', 1, type=int),
                available_copies=request.form.get('total_copies', 1, type=int),
                location=request.form.get('location')
            )
            db.session.add(book)
            db.session.commit()
            flash('Book added successfully!', 'success')
            return redirect(url_for('library.books'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding book: {str(e)}', 'error')
    
    return render_template('library_add_book.html')

@library_bp.route('/books/<int:book_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_book(book_id):
    book = Book.query.get_or_404(book_id)
    
    if request.method == 'POST':
        try:
            book.isbn = request.form['isbn']
            book.title = request.form['title']
            book.author = request.form['author']
            book.publisher = request.form.get('publisher')
            book.publication_year = request.form.get('publication_year', type=int)
            book.genre = request.form.get('genre')
            book.description = request.form.get('description')
            book.total_copies = request.form.get('total_copies', type=int)
            book.available_copies = request.form.get('available_copies', type=int)
            book.location = request.form.get('location')
            
            db.session.commit()
            flash('Book updated successfully!', 'success')
            return redirect(url_for('library.books'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating book: {str(e)}', 'error')
    
    return render_template('library_edit_book.html', book=book)

@library_bp.route('/books/<int:book_id>/delete', methods=['POST'])
@login_required
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    try:
        db.session.delete(book)
        db.session.commit()
        flash('Book deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting book: {str(e)}', 'error')
    
    return redirect(url_for('library.books'))

# Member Management
@library_bp.route('/members')
@login_required
def members():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    
    query = Member.query
    if search:
        query = query.filter(
            (Member.first_name.contains(search)) |
            (Member.last_name.contains(search)) |
            (Member.email.contains(search)) |
            (Member.member_id.contains(search))
        )
    
    members = query.paginate(page=page, per_page=20, error_out=False)
    return render_template('library_members.html', members=members, search=search)

@library_bp.route('/members/add', methods=['GET', 'POST'])
@login_required
def add_member():
    if request.method == 'POST':
        try:
            member = Member(
                member_id=request.form['member_id'],
                first_name=request.form['first_name'],
                last_name=request.form['last_name'],
                email=request.form['email'],
                phone=request.form.get('phone'),
                address=request.form.get('address'),
                member_type=request.form.get('member_type', 'student'),
                status=request.form.get('status', 'active'),
                max_loans=request.form.get('max_loans', 5, type=int)
            )
            db.session.add(member)
            db.session.commit()
            flash('Member added successfully!', 'success')
            return redirect(url_for('library.members'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding member: {str(e)}', 'error')
    
    return render_template('library_add_member.html')

@library_bp.route('/members/<int:member_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_member(member_id):
    member = Member.query.get_or_404(member_id)
    
    if request.method == 'POST':
        try:
            member.member_id = request.form['member_id']
            member.first_name = request.form['first_name']
            member.last_name = request.form['last_name']
            member.email = request.form['email']
            member.phone = request.form.get('phone')
            member.address = request.form.get('address')
            member.member_type = request.form.get('member_type')
            member.status = request.form.get('status')
            member.max_loans = request.form.get('max_loans', type=int)
            
            db.session.commit()
            flash('Member updated successfully!', 'success')
            return redirect(url_for('library.members'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating member: {str(e)}', 'error')
    
    return render_template('library_edit_member.html', member=member)

# Loan Management
@library_bp.route('/loans')
@login_required
def loans():
    page = request.args.get('page', 1, type=int)
    status_filter = request.args.get('status', '')
    
    query = Loan.query
    if status_filter:
        query = query.filter(Loan.status == status_filter)
    
    loans = query.order_by(Loan.created_at.desc()).paginate(page=page, per_page=20, error_out=False)
    return render_template('library_loans.html', loans=loans, status_filter=status_filter)

@library_bp.route('/loans/add', methods=['GET', 'POST'])
@login_required
def add_loan():
    if request.method == 'POST':
        try:
            book_id = request.form.get('book_id', type=int)
            member_id = request.form.get('member_id', type=int)
            loan_days = request.form.get('loan_days', 14, type=int)
            
            book = Book.query.get_or_404(book_id)
            member = Member.query.get_or_404(member_id)
            
            if not book.is_available:
                flash('Book is not available for loan!', 'error')
                return redirect(url_for('library.add_loan'))
            
            if not member.can_borrow:
                flash('Member cannot borrow more books!', 'error')
                return redirect(url_for('library.add_loan'))
            
            loan = Loan(
                book_id=book_id,
                member_id=member_id,
                due_date=datetime.utcnow() + timedelta(days=loan_days)
            )
            
            book.available_copies -= 1
            
            db.session.add(loan)
            db.session.commit()
            flash('Loan created successfully!', 'success')
            return redirect(url_for('library.loans'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error creating loan: {str(e)}', 'error')
    
    books = Book.query.filter(Book.available_copies > 0).all()
    members = Member.query.filter(Member.status == 'active').all()
    return render_template('library_add_loan.html', books=books, members=members)

@library_bp.route('/loans/<int:loan_id>/return', methods=['POST'])
@login_required
def return_book(loan_id):
    loan = Loan.query.get_or_404(loan_id)
    
    try:
        loan.status = 'returned'
        loan.return_date = datetime.utcnow()
        loan.fine_amount = loan.calculated_fine
        
        # Update book availability
        loan.book.available_copies += 1
        
        db.session.commit()
        flash('Book returned successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error returning book: {str(e)}', 'error')
    
    return redirect(url_for('library.loans'))

# API endpoints for AJAX
@library_bp.route('/api/books/search')
@login_required
def search_books():
    query = request.args.get('q', '')
    books = Book.query.filter(
        (Book.title.contains(query)) |
        (Book.author.contains(query)) |
        (Book.isbn.contains(query))
    ).limit(10).all()
    
    return jsonify([{
        'id': book.id,
        'title': book.title,
        'author': book.author,
        'isbn': book.isbn,
        'available': book.is_available
    } for book in books])

@library_bp.route('/api/members/search')
@login_required
def search_members():
    query = request.args.get('q', '')
    members = Member.query.filter(
        (Member.first_name.contains(query)) |
        (Member.last_name.contains(query)) |
        (Member.email.contains(query)) |
        (Member.member_id.contains(query))
    ).limit(10).all()
    
    return jsonify([{
        'id': member.id,
        'name': member.full_name,
        'email': member.email,
        'member_id': member.member_id,
        'can_borrow': member.can_borrow
    } for member in members])

@library_bp.route('/api/loans/overdue')
@login_required
def get_overdue_loans():
    overdue_loans = Loan.query.filter(
        Loan.status == 'active',
        Loan.due_date < datetime.utcnow()
    ).all()
    
    return jsonify([{
        'id': loan.id,
        'book_title': loan.book.title,
        'member_name': loan.member.full_name,
        'due_date': loan.due_date.strftime('%Y-%m-%d'),
        'days_overdue': loan.days_overdue,
        'fine': loan.calculated_fine / 100  # Convert cents to dollars
    } for loan in overdue_loans]) 