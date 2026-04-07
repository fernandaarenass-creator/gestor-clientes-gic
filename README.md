#  Gestor Inteligente de Clientes (GIC)

##  Descripción

Sistema desarrollado en Python basado en Programación Orientada a Objetos (POO) para la gestión de clientes.

Permite administrar distintos tipos de clientes con validaciones, persistencia de datos, interfaz gráfica y simulación de integración con APIs externas.

---

##  Funcionalidades

* ✔ Creación, edición y eliminación de clientes (CRUD)
* ✔ Tipos de clientes:

  * ClienteRegular
  * ClientePremium
  * ClienteCorporativo
* ✔ Validaciones:

  * Email
  * Teléfono
  * Dirección
* ✔ Persistencia de datos:

  * SQLite
  * JSON
* ✔ Interfaz gráfica con Tkinter
* ✔ Integración con API externa
* ✔ Envío de email de bienvenida (simulado)
* ✔ Registro de actividad (logs)
* ✔ Pruebas unitarias

---

##  Tecnologías utilizadas

* Python 3
* SQLite
* Tkinter
* JSON
* Requests

---

##  Estructura del proyecto

```
gestor-clientes-gic/
│
├── main.py
├── requirements.txt
├── README.md
│
├── models/
├── database/
├── services/
├── gui/
├── utils/
└── tests/
```

---

##  Cómo ejecutar

Instalar dependencias:

```
pip install -r requirements.txt
```

Ejecutar aplicación:

```
python main.py
```

---

##  Pruebas

```
python -m unittest
```

---

## UML

El sistema está basado en una clase principal `Cliente` con tres subclases que implementan herencia y polimorfismo:

* ClienteRegular
* ClientePremium
* ClienteCorporativo

---

##  Conceptos aplicados

* Programación Orientada a Objetos
* Herencia
* Polimorfismo
* Encapsulación
* Validaciones
* Persistencia de datos
* Integración con APIs
* Manejo de logs

---

##  Autor

Proyecto desarrollado como solución para la gestión de clientes en una startup tecnológica.
