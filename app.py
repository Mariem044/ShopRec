from flask import Flask, render_template, request, redirect, url_for, session, flash
from recommendation_engine import ContentBasedRecommender, CollaborativeRecommender
from config import DB_CONFIG
import mysql.connector
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Initialize recommenders
content_recommender = ContentBasedRecommender()
collab_recommender = CollaborativeRecommender()

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get featured products
    cursor.execute("SELECT * FROM produit LIMIT 16")
    products = cursor.fetchall()
    
    # Get top-rated suggested products
    cursor.execute("""
        SELECT p.*, AVG(n.note) as avg_rating
        FROM produit p
        LEFT JOIN notes n ON p.id = n.id_produit
        GROUP BY p.id
        HAVING AVG(n.note) IS NOT NULL
        ORDER BY avg_rating DESC
        LIMIT 6
    """)
    suggested_products = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    return render_template('index.html', 
                         products=products,
                         suggested_products=suggested_products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    # Get product details
    cursor.execute("SELECT * FROM produit WHERE id = %s", (product_id,))
    product = cursor.fetchone()
    
    if not product:
        cursor.close()
        conn.close()
        flash('Product not found', 'error')
        return redirect(url_for('index'))
    
    # Get recommendations
    content_recs = content_recommender.get_recommendations(product_id)
    
    collab_recs = []
    if 'user_id' in session:
        collab_recs = collab_recommender.get_recommendations(session['user_id'])
    
    cursor.close()
    conn.close()
    
    return render_template('product.html', 
                         product=product,
                         content_recs=content_recs,
                         collab_recs=collab_recs)

@app.route('/rate', methods=['POST'])
def rate_product():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    user_id = session['user_id']
    product_id = request.form.get('product_id')
    rating = request.form.get('rating')
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
        INSERT INTO notes (id_user, id_produit, note)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE note = %s
        """, (user_id, product_id, rating, rating))
        
        conn.commit()
        flash('Rating saved successfully!', 'success')
    except Exception as e:
        conn.rollback()
        flash('Error saving rating', 'error')
    finally:
        cursor.close()
        conn.close()
    
    return redirect(url_for('product_detail', product_id=product_id))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, nom FROM user WHERE login = %s AND password = %s", 
                       (username, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['nom']
            flash('Logged in successfully!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        username = request.form.get('username')
        password = request.form.get('password')
        address = request.form.get('address')
        
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("""
            INSERT INTO user (nom, login, password, adresse)
            VALUES (%s, %s, %s, %s)
            """, (name, username, password, address))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except Exception as e:
            conn.rollback()
            flash('Error during registration', 'error')
        finally:
            cursor.close()
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)