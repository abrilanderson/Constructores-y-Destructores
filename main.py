# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


class Lapicero:
    """
    Clase que representa un lapicero.
    Demuestra el uso de constructor y destructor.
    """

    def __init__(self, color):
        # Constructor: se ejecuta al crear el objeto
        self.color = color
        print(f"Lapicero de color {self.color} creado.")

    def __del__(self):
        # Destructor: se ejecuta cuando el objeto es eliminado
        print(f"Lapicero de color {self.color} destruido.")


# -------- PROGRAMA PRINCIPAL --------

# Creación del objeto (constructor)
lapicero1 = Lapicero("azul")

# Eliminación del objeto (destructor)
del lapicero1








