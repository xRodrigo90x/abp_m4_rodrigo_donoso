from modulos.validaciones import validar_email, validar_telefono

class Cliente:
    def __init__(self, id_cliente, nombre, email, telefono):
        self.id_cliente = id_cliente
        self.nombre = nombre
        self.email = validar_email(email)
        self.telefono = validar_telefono(telefono)

    def obtener_beneficios(self):
        return "Sin beneficios especiales."

    def __str__(self):
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Email: {self.email}"

class ClientePremium(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, descuento):
        super().__init__(id_cliente, nombre, email, telefono)
        self.descuento = descuento

    def obtener_beneficios(self):
        return f"Descuento del {self.descuento}% en todas las compras."

class ClienteCorporativo(Cliente):
    def __init__(self, id_cliente, nombre, email, telefono, empresa):
        super().__init__(id_cliente, nombre, email, telefono)
        self.empresa = empresa

    def __str__(self):
        return super().__str__() + f" | Empresa: {self.empresa}"