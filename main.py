"""Menú de demostración para los módulos académicos integrados."""

from battery_control import describe_action
from inverter_frequency import validate_frequencies
from mpu6050_registers import find_register


def main():
    """Ejecuta demostraciones de los tres módulos simulados."""
    print("Proyecto académico de automatización — menú de demostración")
    print("1. Clasificar voltaje de batería")
    print("2. Consultar registro MPU6050")
    print("3. Validar frecuencias del inversor")

    choice = input("Selecciona una opción (1-3): ").strip()
    if choice == "1":
        voltage_v = float(input("Voltaje simulado (V): "))
        print(describe_action(voltage_v))
    elif choice == "2":
        query = input("Dirección hexadecimal o nombre del registro: ")
        register = find_register(query)
        print(register if register is not None else "Registro no encontrado.")
    elif choice == "3":
        readings = [60.1, 59.9, 60.0, 59.6, 60.4]
        print("Historial válido:", validate_frequencies(readings))
    else:
        print("Opción no válida.")


if __name__ == "__main__":
    main()
