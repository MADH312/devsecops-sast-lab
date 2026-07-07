from flask import Flask, request
import sqlite3

app = Flask(__name__)

# VULNERABILIDAD 1: Hardcoded Credential / Secret Exposed (Efecto: Robo de credenciales)
API_SECRET_KEY = "super_secret_password_12345"

@app.route("/search")
def search_user():
    username = request.args.get('username')
    
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    
    # VULNERABILIDAD 2: SQL Injection (Efecto: Exfiltración o borrado de la base de datos)
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor.execute(query)
    
    return str(cursor.fetchall())

if __name__ == "__main__":
    app.run(port=5000)
