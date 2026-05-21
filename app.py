from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# DATABASE CONNECTION

conn = sqlite3.connect('store.db', check_same_thread=False)

cursor = conn.cursor()

# PRODUCTS TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS products(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
price TEXT
)
""")

# CART TABLE

cursor.execute("""
CREATE TABLE IF NOT EXISTS cart(
id INTEGER PRIMARY KEY AUTOINCREMENT,
product TEXT,
price TEXT
)
""")

conn.commit()

# LOGIN PAGE

@app.route('/')

def login():

    return render_template('login.html')

# HOME PAGE

@app.route('/home')

def home():

    cursor.execute("SELECT * FROM products")

    products = cursor.fetchall()

    return render_template(
        'home.html',
        products=products
    )

# ADMIN PAGE

@app.route('/admin')

def admin():

    return render_template('admin.html')

# ADD PRODUCT

@app.route('/add_product', methods=['POST'])

def add_product():

    name = request.form['name']

    price = request.form['price']

    cursor.execute(
        "INSERT INTO products(name, price) VALUES(?, ?)",
        (name, price)
    )

    conn.commit()

    return redirect('/home')

# ADD TO CART

@app.route('/add_to_cart/<int:id>')

def add_to_cart(id):

    cursor.execute(
        "SELECT * FROM products WHERE id=?",
        (id,)
    )

    product = cursor.fetchone()

    cursor.execute(
        "INSERT INTO cart(product, price) VALUES(?, ?)",
        (product[1], product[2])
    )

    conn.commit()

    return redirect('/cart')

# CART PAGE

@app.route('/cart')

def cart():

    cursor.execute("SELECT * FROM cart")

    cart_items = cursor.fetchall()

    return render_template(
        'cart.html',
        cart_items=cart_items
    )

# REMOVE FROM CART

@app.route('/remove/<int:id>')

def remove(id):

    cursor.execute(
        "DELETE FROM cart WHERE id=?",
        (id,)
    )

    conn.commit()

    return redirect('/cart')

# CHECKOUT PAGE

@app.route('/checkout')

def checkout():

    cursor.execute("DELETE FROM cart")

    conn.commit()

    return render_template('success.html')

# RUN SERVER

if __name__ == '__main__':

    app.run(debug=True)