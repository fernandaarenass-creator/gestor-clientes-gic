import tkinter as tk
from tkinter import messagebox

from models.cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from database.db import guardar, obtener_clientes, eliminar_cliente, guardar_json
from utils.logger import log
from services.api_service import enviar_bienvenida

def agregar():
    nombre = entry_nombre.get()
    email = entry_email.get()
    telefono = entry_tel.get()
    direccion = entry_dir.get()
    tipo = tipo_var.get()

    if tipo == "Regular":
        cliente = ClienteRegular(nombre, email, telefono, direccion)
    elif tipo == "Premium":
        cliente = ClientePremium(nombre, email, telefono, direccion)
    else:
        cliente = ClienteCorporativo(nombre, email, telefono, direccion)

    if not cliente.validar_email():
        messagebox.showerror("Error", "Email inválido")
        return

    if not cliente.validar_telefono():
        messagebox.showerror("Error", "Teléfono inválido")
        return

    if not cliente.validar_direccion():
        messagebox.showerror("Error", "Dirección inválida")
        return

    guardar(cliente)
    guardar_json(cliente)
    enviar_bienvenida(cliente.email)
    log(f"Cliente creado: {cliente.nombre} - {cliente.tipo()}")

    messagebox.showinfo("Éxito", "Cliente guardado correctamente")

    # limpiar campos
    entry_nombre.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_tel.delete(0, tk.END)
    entry_dir.delete(0, tk.END)

def ver_clientes():
    clientes = obtener_clientes()
    for c in clientes:
        print(c)

def eliminar():
    id_cliente = entry_id.get()
    eliminar_cliente(id_cliente)
    log(f"Cliente eliminado ID: {id_cliente}")
    messagebox.showinfo("Éxito", "Cliente eliminado")

# 🖥️ VENTANA
root = tk.Tk()
root.title("Gestor Inteligente de Clientes")
root.geometry("350x400")

# 📌 FORMULARIO
frame = tk.Frame(root)
frame.pack(pady=10)

# 🔹 Nombre
tk.Label(frame, text="Nombre").grid(row=0, column=0)
entry_nombre = tk.Entry(frame)
entry_nombre.grid(row=0, column=1)

# 🔹 Email
tk.Label(frame, text="Email").grid(row=1, column=0)
entry_email = tk.Entry(frame)
entry_email.grid(row=1, column=1)

# 🔹 Teléfono
tk.Label(frame, text="Teléfono").grid(row=2, column=0)
entry_tel = tk.Entry(frame)
entry_tel.grid(row=2, column=1)

# 🔹 Dirección
tk.Label(frame, text="Dirección").grid(row=3, column=0)
entry_dir = tk.Entry(frame)
entry_dir.grid(row=3, column=1)

# 🔹 Tipo cliente
tk.Label(frame, text="Tipo Cliente").grid(row=4, column=0)
tipo_var = tk.StringVar(value="Regular")
tk.OptionMenu(frame, tipo_var, "Regular", "Premium", "Corporativo").grid(row=4, column=1)

# 🔘 BOTÓN GUARDAR
tk.Button(root, text="Guardar Cliente", command=agregar).pack(pady=10)

# 🔻 SECCIÓN CLIENTES
tk.Label(root, text="Acciones", font=("Arial", 10, "bold")).pack()

# 🔹 ID para eliminar
entry_id = tk.Entry(root)
entry_id.pack()
entry_id.insert(0, "ID cliente")

tk.Button(root, text="Ver clientes", command=ver_clientes).pack(pady=5)
tk.Button(root, text="Eliminar cliente", command=eliminar).pack(pady=5)

root.mainloop()