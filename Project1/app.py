from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def homepage():
    nome = "Pippo"
    return render_template("index.html", nome=nome)
 
@app.route("/prodotti")
def prodotti():
    nome = "Pippo"
    prodotti_list = [
        {"id": 1, "nome": "Laptop", "prezzo": "€1200"},
        {"id": 2, "nome": "Mouse", "prezzo": "€20"},
        {"id": 3, "nome": "Tastiera", "prezzo": "€50"},
        {"id": 4, "nome": "PS5", "prezzo": "€500"},
        {"id": 5, "nome": "Samsung Galaxy S25", "prezzo": "€750"},
        {"id": 6, "nome": "Iphone 17", "prezzo": "€1250"},
        {"id": 7, "nome": "Apple watch Gen3", "prezzo": "€450"},
        {"id": 8, "nome": "Mac Book m4 pro", "prezzo": "€2650"},
        {"id": 9, "nome": "Lenovo PC", "prezzo": "€850"},
        {"id": 10, "nome": "Xiaomi 15tPro", "prezzo": "€550"},
        {"id": 11, "nome": "Monitor Dell", "prezzo": "€500"},
        {"id": 12, "nome": "Galaxy Buds", "prezzo": "€50"}
    ]
    
    return render_template("prodotti.html", nome=nome, prodotti=prodotti_list)

if __name__ == "__main__":
    app.run(debug=True)
