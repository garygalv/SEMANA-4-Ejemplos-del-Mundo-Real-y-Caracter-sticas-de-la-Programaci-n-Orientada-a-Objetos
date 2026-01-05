# EjemplosMundoReal_POO/sistema_reservas.py
# Ejemplo del mundo real: Sistema básico de reservas de hotel

class Habitacion:
    """Clase que representa una habitación de hotel."""
    
    def __init__(self, numero: int, tipo: str, precio_por_noche: float, disponible: bool = True):
        self.numero = numero
        self.tipo = tipo
        self.precio_por_noche = precio_por_noche
        self.__disponible = disponible  # Encapsulamiento: atributo privado

    def reservar(self):
        """Marca la habitación como no disponible."""
        if self.__disponible:
            self.__disponible = False
            print(f"Habitación {self.numero} ({self.tipo}) reservada exitosamente.")
        else:
            print(f"La habitación {self.numero} ya está reservada.")

    def liberar(self):
        """Marca la habitación como disponible nuevamente."""
        self.__disponible = True
        print(f"Habitación {self.numero} liberada.")

    def esta_disponible(self) -> bool:
        return self.__disponible

    def info(self):
        estado = "Disponible" if self.__disponible else "Reservada"
        print(f"Habitación {self.numero} - {self.tipo} - ${self.precio_por_noche:.2f}/noche - {estado}")


class Cliente:
    """Clase que representa a un cliente que realiza reservas."""
    
    def __init__(self, nombre: str, email: str):
        self.nombre = nombre
        self.email = email
        self.reservas = []  # Lista de habitaciones reservadas por este cliente

    def hacer_reserva(self, habitacion: Habitacion):
        """El cliente reserva una habitación si está disponible."""
        if habitacion.esta_disponible():
            habitacion.reservar()
            self.reservas.append(habitacion)
            print(f"{self.nombre} ha reservado la habitación {habitacion.numero}.")
        else:
            print(f"{self.nombre}: La habitación {habitacion.numero} no está disponible.")

    def cancelar_reserva(self, habitacion: Habitacion):
        """Cancela la reserva de una habitación."""
        if habitacion in self.reservas:
            habitacion.liberar()
            self.reservas.remove(habitacion)
            print(f"{self.nombre} canceló la reserva de la habitación {habitacion.numero}.")
        else:
            print(f"{self.nombre} no tiene reservada la habitación {habitacion.numero}.")

    def mostrar_reservas(self):
        if not self.reservas:
            print(f"{self.nombre} no tiene reservas activas.")
        else:
            print(f"Reservas de {self.nombre}:")
            for hab in self.reservas:
                hab.info()


# Ejemplo de uso
if __name__ == "__main__":
    print("=== Sistema de Reservas de Hotel - POO ===\n")

    # Crear habitaciones
    h101 = Habitacion(101, "Sencilla", 80.0)
    h202 = Habitacion(202, "Doble", 120.0)
    h305 = Habitacion(305, "Suite", 200.0)

    # Crear cliente
    cliente = Cliente("Ana López", "ana.lopez@email.com")

    # Interacción
    h101.info()
    cliente.hacer_reserva(h101)
    h101.info()

    cliente.mostrar_reservas()

    cliente.hacer_reserva(h202)
    cliente.mostrar_reservas()

    cliente.cancelar_reserva(h101)
    cliente.mostrar_reservas()