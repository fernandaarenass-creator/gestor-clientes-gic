import tkinter as tk
from tkinter import messagebox
from models.cliente import ClienteRegular, ClientePremium, ClienteCorporativo
from database.db import guardar

def agregar():
    nombre = entry_nombre.get()
    email = entry_email.get()
    telefono = entry_tel.get()
    tipo = tipo_var.get()

    
    if tipo == "Regular":
        cliente = ClienteRegular(nombre, email, telefono)
    elif tipo == "Premium":
        cliente = ClientePremium(nombre, email, telefono)
    else:
        cliente = ClienteCorporativo(nombre, email, telefono)

    guardar(cliente)
    messagebox.showinfo("Éxito", "Cliente guardado correctamente")

    print(f"Cliente guardado: {cliente.nombre} - Tipo: {cliente.tipo()}")

# GUI
root = tk.Tk()
root.title("Gestor Inteligente de Clientes (GIC)")

entry_nombre = tk.Entry(root)
entry_nombre.pack()

entry_email = tk.Entry(root)
entry_email.pack()

entry_tel = tk.Entry(root)
entry_tel.pack()


tipo_var = tk.StringVar(value="Regular")

tk.Label(root, text="Tipo de Cliente").pack()

tk.OptionMenu(root, tipo_var, "Regular", "Premium", "Corporativo").pack()

tk.Button(root, text="Guardar", command=agregar).pack()

root.mainloop()