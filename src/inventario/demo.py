from producto import Producto
from observadores import AlertaStockMinimo, RegistroMovimientos

arroz = Producto(1, "Arroz 5 lb", 45.0, 12, 5)
arroz.agregarObservador(AlertaStockMinimo())
arroz.agregarObservador(RegistroMovimientos())

arroz.registrarVenta(4)
arroz.registrarVenta(4)
arroz.registrarCompra(20)