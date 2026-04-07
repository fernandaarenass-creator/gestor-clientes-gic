import sqlite3

conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    nombre TEXT,
    email TEXT,
    telefono TEXT
)
""")

def guardar(cliente):
    cursor.execute("INSERT INTO clientes VALUES (?, ?, ?)",
                   (cliente.nombre, cliente.email, cliente.telefono))
    conn.commit()