"""Validación de frecuencias simuladas para un inversor solar."""

FREQUENCY_MIN_HZ = 59.5
FREQUENCY_MAX_HZ = 60.5


def validate_frequencies(frequencies):
    """Devuelve True si todas las frecuencias están dentro del rango seguro."""
    for frequency in frequencies:
        if not FREQUENCY_MIN_HZ <= frequency <= FREQUENCY_MAX_HZ:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")
            return False
    return True
