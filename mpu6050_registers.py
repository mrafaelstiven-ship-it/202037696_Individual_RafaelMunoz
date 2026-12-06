"""Diccionario y consulta de registros seleccionados del MPU6050."""

MPU6050_REGISTERS = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "access": "R",
        "description": "Byte alto de la medición de aceleración del eje X.",
        "paired_register": "0x3C",
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "access": "R",
        "description": "Byte alto de la medición de aceleración del eje Y.",
        "paired_register": "0x3E",
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "access": "R/W",
        "description": "Control de energía, reposo y fuente de reloj.",
        "sleep_bit_mask": 0x40,
    },
}


def find_register(query):
    """Busca un registro por dirección hexadecimal o nombre."""
    normalized_query = query.strip().upper()
    if normalized_query.startswith("0X"):
        return MPU6050_REGISTERS.get(normalized_query)

    for details in MPU6050_REGISTERS.values():
        if details["register_name"] == normalized_query:
            return details
    return None


def query_register(query, max_attempts=3):
    """Solicita una consulta interactiva con un máximo de intentos."""
    for attempt in range(1, max_attempts + 1):
        register = find_register(query)
        if register is not None:
            return register
        print(f"No se encontró el registro (intento {attempt}/{max_attempts}).")
        if attempt < max_attempts:
            query = input("Escribe una dirección o nombre de registro: ")
    return None
