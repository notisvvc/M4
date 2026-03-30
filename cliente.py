class Cliente:
    def __init__(self,id_cliente, nombre, rut, email, telefono, direccion):
        self.__id_cliente = id_cliente
        self.__nombre = nombre
        self.__rut = rut
        self.__email = email
        self.__telefono = telefono
        self.__direccion = direccion
        self.__activo = True

    def get_id_cliente(self):
        return self.__id_cliente
    
    def get_nombre(self):
        return self.__nombre
    
    def get_rut(self):
        return self.__rut
    
    def get_email(self):
        return self.__email
    
    def get_telefono(self):
        return self.__telefono

    def get_direccion(self):
        return self.__direccion
    
    def get_activo(self):
        return self.__activo

    def set_nombre(self, nombre):
        self.__nombre = nombre
    
    def set_rut(self, rut):
        self.__rut = rut
    
    def set_email(self, email):
        self.__email = email
    
    def set_telefono(self, telefono):
        self.__telefono = telefono

    def set_direccion(self, direccion):
        self.__direccion = direccion

    def set_activo(self, activo):
        self.__activo = activo

    def mostrar_info(self):
        return (f"Información del cliente {self.__id_cliente}, "
        f"Nombre: {self.__nombre}, "
        f"Rut: {self.__rut}, "
        f"Email: {self.__email}, "
        f"Telefono: {self.__telefono}, "
        f"Dirección: {self.__direccion}"
        f"Activo: {self.__activo}")
    
    
    def __str__(self):
        return self.mostrar_info()