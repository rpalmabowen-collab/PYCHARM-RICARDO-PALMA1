class Vehiculo:
    '''
    Clase Vehiculo para representar un vehículo
    '''

    def __init__(self, marca, modelo, anio, motor):
        self._marca = marca
        self._modelo = modelo
        self._motor = motor
        self._anio = anio
        self._encendido = False
        self._apagado = True

    """"Metodos de property y setter"""

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, new_marca):
        self._marca = new_marca

    # Property para modelo
    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, new_modelo):
        self._modelo = new_modelo

    # Property para anio
    @property
    def anio(self):
        return self._anio

    @anio.setter
    def anio(self, new_anio):
        self._anio = new_anio

    # Property para motor
    @property
    def motor(self):
        return self._motor

    @motor.setter
    def motor(self, new_motor):
        self._motor = new_motor

    """"Metodos de Comportamiento"""

    def encendido(self):
        self._encendido = True
        print(f"El vehiculo marca {self._marca} encendido")

    def apagado(self):
        self._apagado = False
        print(f"El vehiculo marca {self._marca} apagado")

    def __str__(self):
        return f"vehiculo: {self.__dict__}"


GTR = Vehiculo(marca="GTR", modelo="BMW", anio=2023, motor="V6")
GTR.encendido()
print(GTR)  # Para probar __str__
