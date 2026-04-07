import sqlite3
import json

conn = sqlite3.connect("clientes.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    nombre TEXT,
    email TEXT,
    telefono TEXT,
    direccion TEXT
)
""")

def guardar(cliente):
    cursor.execute("INSERT INTO clientes VALUES (?, ?, ?, ?)",
                   (cliente.nombre, cliente.email, cliente.telefono, cliente.direccion))
    conn.commit()

def obtener_clientes():
    cursor.execute("SELECT rowid, * FROM clientes")
    return cursor.fetchall()

def eliminar_cliente(id_cliente):
    cursor.execute("DELETE FROM clientes WHERE rowid=?", (id_cliente,))
    conn.commit()

def actualizar_cliente(id_cliente, nombre, email, telefono, direccion):
    cursor.execute("""
    UPDATE clientes
    SET nombre=?, email=?, telefono=?, direccion=?
    WHERE rowid=?
    """, (nombre, email, telefono, direccion, id_cliente))
    conn.commit()

# JSON
def guardar_json(cliente):
    data = {
        "nombre": cliente.nombre,
        "email": cliente.email,
        "telefono": cliente.telefono,
        "direccion": cliente.direccion
    }

    with open("clientes.json", "a") as f:
        json.dump(data, f)
        f.write("\n")