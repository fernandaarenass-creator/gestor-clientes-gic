import requests

def validar_email_api(email):
    try:
        r = requests.get(f"https://api.eva.pingutil.com/email?email={email}")
        return r.json()
    except:
        return {"error": "API no disponible"}

def enviar_bienvenida(email):
    print(f"Email de bienvenida enviado a {email}")