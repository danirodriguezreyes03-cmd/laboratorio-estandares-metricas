class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        descuento = self.precio * (porcentaje / 100)
        self.precio -= descuento
        return self.precio

    def actualizar_stock(self, cantidad):
        self.stock += cantidad
        return self.stock

    def obtener_info(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio} | Stock: {self.stock}"