from Vehiculo import Vehiculo

class Automovil(Vehiculo):
    def __init__(self, marca: str, modelo: str, anio: int, motor: str, num_puertas: int):
        super().__init__(marca=marca, modelo=modelo, anio=anio, motor=motor)
        self._num_puertas = num_puertas
        self.__maletero_abierto = False
        self.__claxon_tocado = False

    @property
    def num_puertas(self):
        return self._num_puertas

    @num_puertas.setter
    def num_puertas(self, nuevas_puertas):
        self._num_puertas = nuevas_puertas

    def abrir_maletero(self):
        self.__maletero_abierto = True
        print("El maletero se abrió")

    def tocar_claxon(self):
        self.__claxon_tocado = True
        print("Tocaron el claxon")

    def __str__(self):
        return f"Automovil(marca={self.marca}, modelo={self.modelo}, anio={self.anio}, motor={self.motor}, num_puertas={self.num_puertas}, maletero_abierto={self.__maletero_abierto}, claxon_tocado={self.__claxon_tocado})"

auto1 = Automovil("Toyota", "Corolla", 2020, "V4", 4)

print(auto1)
auto1.abrir_maletero()
auto1.tocar_claxon()
