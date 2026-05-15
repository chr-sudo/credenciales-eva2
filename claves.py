from flask import Flask, request
import sqlite3
import hashlib

app = Flask(__name__)

conexion = sqlite3.connect("usuarios.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios(
id INTEGER PRIMARY KEY AUTOINCREMENT,
usuario TEXT,
password TEXT
)
""")

conexion.commit()

usuarios = [
("Christian", "clave123"),
("Invitado", "admin456")
]

for user, password in usuarios:

    hash_password = hashlib.sha256(password.encode()).hexdigest()

    cursor.execute(
    "INSERT INTO usuarios(usuario,password) VALUES(?,?)",
    (user, hash_password)
    )

conexion.commit()
conexion.close()

@app.route("/")

def inicio():

    return """
    <h1>Sistema de Credenciales</h1>
    <p>Use /login?usuario=nombre&password=clave</p>
    """

@app.route("/login")

def login():

    usuario = request.args.get("usuario")
    password = request.args.get("password")

    hash_password = hashlib.sha256(password.encode()).hexdigest()

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    cursor.execute(
    "SELECT * FROM usuarios WHERE usuario=? AND password=?",
    (usuario, hash_password)
    )

    resultado = cursor.fetchone()

    conexion.close()

    if resultado:

        return f"Bienvenido {usuario}"

    else:

        return "Credenciales incorrectas"

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
