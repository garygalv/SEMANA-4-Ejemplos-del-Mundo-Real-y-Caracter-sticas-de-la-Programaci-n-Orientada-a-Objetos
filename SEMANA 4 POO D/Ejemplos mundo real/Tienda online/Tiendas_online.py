# EjemplosMundoReal_POO/tienda_online.py
# Ejemplo del mundo real: Tienda online básica

class Producto:
    """Clase que representa un producto en la tienda."""
    
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def reducir_stock(self, cantidad: int):
        """Reduce el stock si hay suficiente."""
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"{cantidad} unidades de '{self.nombre}' vendidas. Stock restante: {self.stock}")
        else:
            print(f"No hay suficiente stock de '{self.nombre}'. Disponible: {self.stock}")

    def info(self):
        print(f"{self.nombre} - Precio: ${self.precio:.2f} - Stock: {self.stock}")


class Carrito:
    """Clase que representa el carrito de compras de un cliente."""
    
    def __init__(self):
        self.items = {}  # diccionario: producto -> cantidad

    def agregar_producto(self, producto: Producto, cantidad: int = 1):
        """Agrega un producto al carrito."""
        if cantidad <= producto.stock:
            if producto in self.items:
                self.items[producto] += cantidad
            else:
                self.items[producto] = cantidad
            producto.reducir_stock(cantidad)
            print(f"Agregado {cantidad} de '{producto.nombre}' al carrito.")
        else:
            print(f"No se puede agregar {cantidad} de '{producto.nombre}'. Stock insuficiente.")

    def calcular_total(self) -> float:
        total = 0
        for prod, cant in self.items.items():
            total += prod.precio * cant
        return total

    def mostrar_carrito(self):
        if not self.items:
            print("El carrito está vacío.")
        else:
            print("\n=== Contenido del carrito ===")
            for prod, cant in self.items.items():
                print(f"{prod.nombre} x{cant} - ${prod.precio * cant:.2f}")
            print(f"Total: ${self.calcular_total():.2f}")


# Ejemplo de uso
if __name__ == "__main__":
    print("=== Tienda Online - POO ===\n")

    # Crear productos
    laptop = Producto("Laptop Dell", 1200.0, 5)
    mouse = Producto("Mouse inalámbrico", 25.0, 20)
    teclado = Producto("Teclado mecánico", 80.0, 10)

    # Crear carrito
    carrito = Carrito()

    # Interacción
    laptop.info()
    mouse.info()

    carrito.agregar_producto(laptop, 1)
    carrito.agregar_producto(mouse, 2)
    carrito.agregar_producto(teclado, 1)

    carrito.mostrar_carrito()