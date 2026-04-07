import re

class Cliente:
    def __init__(self, nombre, email, telefono):
        self.nombre = nombre
        self.email = email
        self.telefono = telefono

    def validar_email(self):
        return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', self.email)

    def __str__(self):
        return f"{self.nombre} - {self.email}"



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