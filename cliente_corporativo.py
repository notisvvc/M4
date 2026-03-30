from modulos.cliente import Cliente

class ClienteCorporativo(Cliente):
    def __init__(self,id_cliente, nombre, rut, email, telefono, direccion, razon):
        super().__init__(id_cliente, nombre, rut, email, telefono, direccion)
        self.__razon = razon
        self.__descuento = 0

    def beneficio_exclusivo(self, descuento = 0.2):
        self.__descuento = descuento
        print(f"Descuento del {100*descuento:.1f}% activado!")

    def set_razon(self, razon):
        self.__razon = razon

    def mostrar_info(self):
        return f"Cliente Corporativo.\n" + super().mostrar_info() + f"Razón social: {self.__razon}"
