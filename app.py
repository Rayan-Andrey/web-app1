#importa de un paquete llamado flask, una clase llamada Flask
from flask import Flask, render_template, request
from entities.animal import Animal
from entities.book import Book
from entities.palindrome import Palindrome
from entities.tombola import Tombola
#Estamos creando un objeto a partir del constructor de la clase 
app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/animals')
def animals():
    return render_template('animals.html', animals=Animal.get_list())
    

@app.route('/books')
def books():
    return render_template('books.html', books=Book.get_list())

@app.route('/tombola', methods =['GET','POST'])
def tombola():
    if request.method == 'POST':
        number_a = int (request.form.get('number_a'))
        number_b = int(request.form.get('number_b'))
        number_c = int(request.form.get('number_c'))
    
        t = Tombola(number_a,number_b,number_c)
        result = t.tienes_suerte()
        return render_template("result_tombola.html", result = result)

    return render_template('tombola.html')    




@app.route('/palindrome', methods =['GET','POST'])
def palindrome():
    if request.method == 'POST':
        input_phrase = request.form.get('input_phrase','')
         
        p = Palindrome(input_phrase)
        result = p.is_palindrome()
        return render_template("result.html", result = result)

    return render_template('palindrome.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5150)