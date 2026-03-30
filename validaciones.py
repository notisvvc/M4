import re
from modulos.excepciones import *

def validar_email(email):
    patron = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    
    if not re.match(patron, email):
        raise EmailInvalidoError("Email inválido!")
    return True

def validar_telefono(telefono):
    patron = r"^9\d{8}$"

    if not re.match(patron, telefono):
        raise TelefonoInvalidoError("Teléfono inválido!")
    return True

def validar_direccion(direccion):
    if not direccion or len(direccion.strip()) < 5:
        raise DireccionInvalidaError("Dirección inválida!")
    return True

def validar_id(id, clientes):
    for item in clientes:
        if item.get_id_cliente() == id:
            raise ClienteExistenteError("Id no disponible!")
    return True

