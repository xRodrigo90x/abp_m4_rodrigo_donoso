import re

class ValidationError(Exception):
    """Excepción personalizada para errores de validación."""
    pass

def validar_email(email):
    regex = r'^[a-z0-9]+[\._]?[a-z0-9]+[@]\w+[.]\w+$'
    if not re.search(regex, email):
        raise ValidationError(f"Email inválido: {email}")
    return email

def validar_telefono(telefono):
    if len(str(telefono)) < 8:
        raise ValidationError("El teléfono debe tener al menos 8 dígitos.")
    return telefono