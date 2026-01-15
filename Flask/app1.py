from flask import Flask, render_template # pyright: ignore[reportMissingImports]
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def homepage():
    ora_corrente = datetime.now().strftime("%H:%M:%S del %d/%m/%Y")
    return render_template("index.html", data_e_ora=ora_corrente)

@app.route('/saluti/<nome>')
def saluta_utente(nome):
    return render_template("saluti.html", nome_utente=nome)

if __name__ == '__main__':
    app.run(debug=True)
