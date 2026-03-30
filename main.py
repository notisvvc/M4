import os
from modulos.cliente import Cliente
from modulos.cliente_regular import ClienteRegular
from modulos.cliente_premium import ClientePremium
from modulos.cliente_corporativo import ClienteCorporativo
from modulos.gestor_clientes import GestorClientes
from modulos.excepciones import *
from modulos.validaciones import *

def menu():
    print("\n=== GIC ===")
    print("1) Agregar cliente regular")
    print("2) Agregar cliente premium")
    print("3) Agregar empresa (cliente corporativo)")
    print("4) Listar clientes")
    print("5) Eliminar cliente")
    print("0) Salir")

def solicita_datos():
    id = int(input("ID: "))
    nom = input("Nombre: ")
    rut = input("RUT: ")
    email = input("Email: ")
    tel = input("Teléfono: ")
    dire = input("Dirección: ")
    return id, nom, rut, email, tel, dire

gestor01 = GestorClientes()

while True:

    menu()
    op = input("Opción: ")
    copia_clientes = gestor01.get_clientes()

    if op == "1":
        try:
            id, nom, rut, email, tel, dire = solicita_datos()
            validar_id(id, copia_clientes)
            validar_email(email)
            validar_direccion(dire)
            validar_telefono(tel)

        except ClienteExistenteError:
            print("El cliente ya existe (id no disponible)")
            continue
        except EmailInvalidoError:
            print("Email inválido")
            continue
        except DireccionInvalidaError:
            print("Dirección inválida. (muy corta)")
            continue
        except TelefonoInvalidoError:
            print("Teléfono inválido")
            continue
        

        instancia = ClienteRegular(id,nom,rut,email,tel,dire)
        gestor01.agregar(instancia)
        print("Cliente regular agregado!")


    elif op == "2":
        try:
            id, nom, rut, email, tel, dire = solicita_datos()
            validar_id(id, copia_clientes)
            validar_email(email)
            validar_direccion(dire)
            validar_telefono(tel)

        except ClienteExistenteError:
            print("El cliente ya existe (id no disponible)")
            continue
        except EmailInvalidoError:
            print("Email inválido")
            continue
        except DireccionInvalidaError:
            print("Dirección inválida. (muy corta)")
            continue
        except TelefonoInvalidoError:
            print("Teléfono inválido")
            continue
        
        instancia = ClientePremium(id,nom,rut,email,tel,dire)
        gestor01.agregar(instancia)
        print("Cliente premium agregado!")

    elif op == "3":
        try:
            id, nom, rut, email, tel, dire = solicita_datos()
            validar_id(id, copia_clientes)
            validar_email(email)
            validar_direccion(dire)
            validar_telefono(tel)

        except ClienteExistenteError:
            print("El cliente ya existe (id no disponible)")
            continue
        except EmailInvalidoError:
            print("Email inválido")
            continue
        except DireccionInvalidaError:
            print("Dirección inválida. (muy corta)")
            continue
        except TelefonoInvalidoError:
            print("Teléfono inválido")
            continue
        
        razon = input("Razon Social: ")

        instancia = ClienteCorporativo(id,nom,rut,email,tel,dire,razon)
        gestor01.agregar(instancia)
        print("Empresa agregada!")

    elif op == "4":
        gestor01.listar()
    
    elif op == "5":
        rut_elim = input("Entre el RUT del cliente a eliminar: ")
        respuesta = gestor01.eliminar_rut(rut_elim)
        if respuesta:
            print("Cliente eliminado correctamente")
    elif op == "0":
        break
    else: 
        print("Opción inválida!")

print("Programa finalizado...")
    