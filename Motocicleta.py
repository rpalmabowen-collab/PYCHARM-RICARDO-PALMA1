from Vehiculo import Vehiculo

'''
Clase Hija 2: Motocicleta
'''

class Motocicleta(Vehiculo):
    def __init__(self, marca: str, modelo: str, anio: int, cilindraje: int):
        Vehiculo.__init__(self, marca=marca, modelo=modelo, anio=anio)
        self.__cilindraje = cilindraje
        self.__hacer_caballito = False
        self.__patada_arranque = False

    @property
    def cilindraje(self):
        return self.__cilindraje

    @cilindraje.setter
    def cilindraje(self, nuevo_cilindraje):
        self.__cilindraje = nuevo_cilindraje

    def hacer_caballito(self):
        self.__hacer_caballito = True
        print(f"Se ha hecho caballito")

    def patada_arranque(self):
        self.__patada_arranque = True
        print(f"Se ha usado el arranque")

    def __str__(self):
        return f"Motocicleta: {self.__dict__.__str__()}"

# Ejemplo de uso
moto1 = Motocicleta("Yamaha", "R3", 2019, 300)

print(moto1)
moto1.hacer_caballito()
moto1.patada_arranque()
