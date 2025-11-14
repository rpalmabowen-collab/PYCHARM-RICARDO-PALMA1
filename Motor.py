from Vehiculo import Vehiculo
from Automovil import Automovil
from Motocicleta import Motocicleta
from Motor import Motor

if __name__ == "__main__":
    # Crear motores
    motor_auto1 = Motor("Gasolina", 120)
    motor_auto2 = Motor("Diesel", 150)
    motor_moto1 = Motor("Gasolina", 80)
    motor_moto2 = Motor("Eléctrico", 60)

    # Crear automóviles
    auto1 = Automovil("Toyota", "Corolla", 2020, 5)
    auto2 = Automovil("Ford", "Focus", 2021, 5)

    # Asignar motores a los automóviles
    auto1.motor = motor_auto1
    auto2.motor = motor_auto2

    # Crear motocicletas
    moto1 = Motocicleta("Yamaha", "R3", 2019, 300)
    moto2 = Motocicleta("Zero", "SR/F", 2022, 0)

    # Asignar motores a las motocicletas
    moto1.motor = motor_moto1
    moto2.motor = motor_moto2

    # Demostración de métodos
    print(auto1.encender())
    print(auto1.apagar())
    print(auto1.tocar_claxon())
    print(auto1.abrir_maletero())
    print(moto1.hacer_caballito())
    print(moto2.patada_arranque())
    print(motor_auto1.encender_motor())

    # Mostrar objetos con str()
    print("\n--- Vehículos ---")
    print(auto1)
    print(auto2)
    print(moto1)
    print(moto2)

