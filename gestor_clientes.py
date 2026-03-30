from modulos.cliente import Cliente

class GestorClientes:
    def __init__(self):
        self.__clientes = []
    
    def get_clientes(self):
        return self.__clientes

    def agregar(self, cliente):
        if isinstance(cliente, Cliente):
            self.__clientes.append(cliente)
        else:
            print("Cliente inválido!")

    def listar(self):
        if len(self.__clientes) > 0:
            print("LISTADO DE CLIENTES REGISTRADOS")
            print("================================")
            
            
            for item in self.__clientes:
                if item.get_activo():
                    print(item)
        else:
            print("No hay clientes registrados!")
    
    def eliminar_rut(self, rut):
        indice = -1
        for i, item in enumerate(self.__clientes):
            if item.get_rut() == rut:
                indice = i
                print("Cliente encontrado. Datos:")
                print(item)
                confirmacion = input("Está seguro de borrar al cliente? (Si/No)")

                break

        if indice != -1 and confirmacion.lower() == "si":
            #self.__clientes.pop(indice)
            self.__clientes[indice].set_activo(False) 
            return True
        else:
            print("RUT no encontrado! u operación abortada")
            return False
    
    
    def eliminar_id(self, id):
        indice = -1
        for i, item in enumerate(self.__clientes):
            if item.get_id_cliente() == id:
                indice = i
                break

        if indice != -1:
            self.__clientes.pop(indice)
        else:
            print("Id no encontrado!")