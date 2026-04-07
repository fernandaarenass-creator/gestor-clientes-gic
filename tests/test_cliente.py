import unittest
from models.cliente import Cliente

class TestCliente(unittest.TestCase):

    def test_email(self):
        c = Cliente("Test", "test@mail.com", "12345678", "calle falsa")
        self.assertTrue(c.validar_email())

if __name__ == "__main__":
    unittest.main()