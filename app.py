#importa de un paquete llamado flask, una clase llamada Flask
from flask import Flask, render_template
from entities.animal import Animal
from entities.book import Book
#Estamos creando un objeto a partir del constructor de la clase 
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/animals')
def animals():
    return render_template('animals.html', animals=Animal.get_list())
    return render_template('animals.html')

@app.route('/books')
def books():
    return render_template('books.html', books=Book.get_list())
    return render_template('books.html')

if __name__ == '__main__':
    app.run()