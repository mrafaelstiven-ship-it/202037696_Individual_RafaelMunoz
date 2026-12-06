"""Lógica simulada de decisión para el banco de baterías del escenario INA219."""

VOLTAGE_MIN_V = 21.0
VOLTAGE_FLOAT_MAX_V = 27.5
VOLTAGE_CUTOFF_V = 30.0


def classify_battery_voltage(voltage_v):
    """Devuelve la acción de control indicada por el voltaje simulado."""
    if voltage_v > VOLTAGE_CUTOFF_V:
        return "OPEN_CIRCUIT"
    if voltage_v < VOLTAGE_MIN_V:
        return "DISCONNECT_NONPRIORITY_LOAD"
    if voltage_v <= VOLTAGE_FLOAT_MAX_V:
        return "SAFE_FLOAT"
    return "ENABLE_THERMAL_DISSIPATOR"


def describe_action(voltage_v):
    """Entrega un mensaje legible para la acción de control."""
    action = classify_battery_voltage(voltage_v)
    messages = {
        "OPEN_CIRCUIT": "PELIGRO: sobretensión extrema; abrir el circuito.",
        "DISCONNECT_NONPRIORITY_LOAD": (
            "Protección: desconectar la carga no prioritaria."
        ),
        "SAFE_FLOAT": "Sistema dentro del intervalo de flotación segura.",
        "ENABLE_THERMAL_DISSIPATOR": "Protección: activar el disipador térmico.",
    }
    return messages[action]
