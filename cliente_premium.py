from modulos.cliente import Cliente

class ClientePremium(Cliente):
    def __init__(self,id_cliente, nombre, rut, email, telefono, direccion):
        super().__init__(id_cliente, nombre, rut, email, telefono, direccion)
        self.__descuento = 0

    def beneficio_exclusivo(self, descuento = 0.1):
        self.__descuento = descuento
        print(f"Descuento del {100*descuento:.1f}% activado!")

    def mostrar_info(self):
        return f"Cliente Premium.\n" + super().mostrar_info()