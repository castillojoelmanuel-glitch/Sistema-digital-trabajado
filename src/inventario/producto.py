from observador import ObservadorStock
from validaciones import validar_cantidad, validar_stock


class Producto:
    """Sujeto observado: notifica cuando cambia su stock (RF02)."""

    def __init__(self, id, nombre, precio, stock, stockMinimo):
        validar_stock(stock, "El stock inicial")
        validar_stock(stockMinimo, "El stock mínimo")
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.stockMinimo = stockMinimo
        self._observadores = []

    def agregarObservador(self, observador):
        if not isinstance(observador, ObservadorStock):
            raise TypeError("El observador debe implementar ObservadorStock")
        if observador not in self._observadores:
            self._observadores.append(observador)

    def quitarObservador(self, observador):
        self._observadores.remove(observador)

    def _notificar(self, motivo):
        for observador in list(self._observadores):
            try:
                observador.actualizar(self, motivo)
            except Exception as error:
                print(f"AVISO: el observador {type(observador).__name__} "
                      f"falló: {error}")

    def registrarVenta(self, cantidad):
        """RF04: descuenta del stock la cantidad vendida."""
        validar_cantidad(cantidad)
        self._aplicar(-cantidad, "Venta")

    def registrarCompra(self, cantidad):
        """RF06: incrementa el stock con la cantidad recibida."""
        validar_cantidad(cantidad)
        self._aplicar(cantidad, "Compra")

    def registrarDevolucion(self, cantidad):
        """Devolución de un cliente: reincorpora la cantidad al stock."""
        validar_cantidad(cantidad)
        self._aplicar(cantidad, "Devolución")

    def _aplicar(self, variacion, motivo):
        if self.stock + variacion < 0:
            raise ValueError("Stock insuficiente")
        self.stock += variacion
        self._notificar(motivo)
