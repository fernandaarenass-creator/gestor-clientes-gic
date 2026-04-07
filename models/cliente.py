import re

class Cliente:
    def __init__(self, nombre, email, telefono, direccion):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono
        self.direccion = direccion

    def validar_email(self):
        return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', self.email)

    def validar_telefono(self):
        return self.telefono.isdigit() and len(self.telefono) >= 8

    def validar_direccion(self):
        return len(self.direccion) > 5

    def __str__(self):
        return f"{self.nombre} - {self.email}"

# 🔽 HERENCIA
class ClienteRegular(Cliente):
    def tipo(self):
        return "Regular"

class ClientePremium(Cliente):
    def tipo(self):
        return "Premium"

    def beneficio(self):
        return "Descuento 20%"

class ClienteCorporativo(Cliente):
    def tipo(self):
        return "Corporativo"

    def beneficio(self):
        return "Atención personalizada"