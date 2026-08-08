class CarroCompra:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def calcular_total(self):
        total = 0
        for prod in self.productos:
            total += prod.precio
        return total

    def vaciar_carro(self):
        self.productos.clear()