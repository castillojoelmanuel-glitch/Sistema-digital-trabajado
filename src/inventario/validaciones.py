"""Validaciones de datos del control de existencias."""


def es_entero(valor):
    """Indica si el valor es un entero (se excluyen los booleanos)."""
    return isinstance(valor, int) and not isinstance(valor, bool)


def validar_stock(valor, nombre):
    """El stock inicial y el stock mínimo deben ser enteros mayores o iguales a 0."""
    if not es_entero(valor) or valor < 0:
        raise ValueError(f"{nombre} debe ser un entero mayor o igual a 0")


def validar_cantidad(cantidad):
    """La cantidad de una venta o compra debe ser un entero mayor que 0."""
    if not es_entero(cantidad) or cantidad <= 0:
        raise ValueError("La cantidad debe ser un entero mayor que 0")