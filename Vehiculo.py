class Motor:
    def __init__(self, tipo, potencia):
        self._tipo = tipo
        self._potencia = potencia

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, value):
        if not isinstance(value, str) or not value:
            raise ValueError("El tipo debe ser una cadena no vacía.")
        self._tipo = value

    @property
    def potencia(self):
        return self._potencia

    @potencia.setter
    def potencia(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("La potencia debe ser un número positivo.")
        self._potencia = value

    def encender_motor(self):
        print(f"El motor {self._tipo} de {self._potencia} HP se ha encendido.")

    def detener_motor(self):
        print(f"El motor {self._tipo} de {self._potencia} HP se ha detenido.")

    def __str__(self):
        return f"Motor: Tipo={self._tipo}, Potencia={self._potencia} HP"


class Vehiculo:
    def __init__(self, marca, modelo, anio, motor):
        self._marca = marca
        self._modelo = modelo
        self._anio = anio
        self._motor = motor  # Composición: objeto Motor

    @property
    def marca(self):
        return self._marca

    @marca.setter
    def marca(self, value):
        if not isinstance(value, str) or not value:
            raise ValueError("La marca debe ser una cadena no vacía.")
        self._marca = value

    @property
    def modelo(self):
        return self._modelo

    @modelo.setter
    def modelo(self, value):
        if not isinstance(value, str) or not value:
            raise ValueError("El modelo debe ser una cadena no vacía.")
        self._modelo = value

    @property
    def anio(self):
        return self._anio

    @anio.setter
    def anio(self, value):
        if not isinstance(value, int) or value < 1886:  # Año del primer automóvil
            raise ValueError("El año debe ser un entero mayor o igual a 1886.")
        self._anio = value

    @property
    def motor(self):
        return self._motor

    @motor.setter
    def motor(self, value):
        if not isinstance(value, Motor):
            raise ValueError("El motor debe ser un objeto de la clase Motor.")
        self._motor = value

    def encender(self):
        print(f"El vehículo {self._marca} {self._modelo} se ha encendido.")
        self._motor.encender_motor()

    def apagar(self):
        print(f"El vehículo {self._marca} {self._modelo} se ha apagado.")
        self._motor.detener_motor()

    def __str__(self):
        return f"Vehículo: Marca={self._marca}, Modelo={self._modelo}, Año={self._anio}, {self._motor}"


class Automovil(Vehiculo):
    def __init__(self, marca, modelo, anio, motor, numero_de_puertas):
        super().__init__(marca, modelo, anio, motor)
        self._numero_de_puertas = numero_de_puertas

    @property
    def numero_de_puertas(self):
        return self._numero_de_puertas

    @numero_de_puertas.setter
    def numero_de_puertas(self, value):
        if not isinstance(value, int) or value < 2:
            raise ValueError("El número de puertas debe ser un entero mayor o igual a 2.")
        self._numero_de_puertas = value

    def abrir_maletero(self):
        print(f"El maletero del automóvil {self._marca} {self._modelo} se ha abierto.")

    def tocar_claxon(self):
        print(f"El claxon del automóvil {self._marca} {self._modelo} ha sonado: ¡Bip Bip!")

    def __str__(self):
        return f"{super().__str__()}, Número de Puertas={self._numero_de_puertas}"


class Motocicleta(Vehiculo):
    def __init__(self, marca, modelo, anio, motor, cilindraje):
        super().__init__(marca, modelo, anio, motor)
        self._cilindraje = cilindraje

    @property
    def cilindraje(self):
        return self._cilindraje

    @cilindraje.setter
    def cilindraje(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("El cilindraje debe ser un número positivo.")
        self._cilindraje = value

    def hacer_caballito(self):
        print(f"La motocicleta {self._marca} {self._modelo} está haciendo un caballito.")

    def usar_patada_arranque(self):
        print(f"La motocicleta {self._marca} {self._modelo} se ha arrancado con patada.")

    def __str__(self):
        return f"{super().__str__()}, Cilindraje={self._cilindraje} cc"


# Clase Principal (Código de ejecución)
if __name__ == "__main__":
    # Crear motores
    motor1 = Motor("Gasolina", 150)
    motor2 = Motor("Eléctrico", 100)
    motor3 = Motor("Gasolina", 200)
    motor4 = Motor("Diesel", 120)

    # Crear automóviles
    auto1 = Automovil("Toyota", "Corolla", 2020, motor1, 4)
    auto2 = Automovil("Honda", "Civic", 2019, motor2, 4)

    # Crear motocicletas
    moto1 = Motocicleta("Yamaha", "R1", 2021, motor3, 1000)
    moto2 = Motocicleta("Kawasaki", "Ninja", 2022, motor4, 600)

    # Ejecutar métodos de comportamiento
    print("=== Demostración de Automóviles ===")
    auto1.encender()
    auto1.abrir_maletero()
    auto1.tocar_claxon()
    auto1.apagar()

    print("\n=== Demostración de Motocicletas ===")
    moto1.encender()
    moto1.hacer_caballito()
    moto1.usar_patada_arranque()
    moto1.apagar()

    # Imprimir objetos
    print("\n=== Información de Vehículos ===")
    print(auto1)
    print(auto2)
    print(moto1)
    print(moto2)

    
       
