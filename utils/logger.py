import datetime

def log(mensaje):
    with open("log.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} - {mensaje}\n")