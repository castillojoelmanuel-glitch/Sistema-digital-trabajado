# Nota de versión v0.3.0

**Fecha:** 26 de diciembre de 2026

## Resumen
Esta versión agrega la operación de devolución al control de existencias e incorpora al proyecto la integración continua y la gestión de configuración: ramas de trabajo, pull requests protegidos y versionado semántico.

## Cambios principales
- **Funcionalidad:** `Producto.registrarDevolucion(cantidad)` reincorpora al stock lo devuelto por un cliente y lo notifica a los observadores con el motivo «Devolución».
- **Calidad:** `agregarObservador` rechaza objetos que no implementen `ObservadorStock` (acción A3). El conjunto de pruebas llega a 40, con cobertura superior al 98 %.
- **Integración continua:** flujo en GitHub Actions que ejecuta las pruebas, verifica la cobertura mínima del 95 % y mide métricas en Python 3.12 y 3.14.
- **Gestión de configuración:** guía `CONTRIBUTING.md`, plantilla de pull request y regla de protección de `main`.

## Integración
Pull requests #20, #21 y #22, fusionados con las verificaciones en verde.

## Compatibilidad
La nueva operación es aditiva: no modifica `registrarVenta` ni `registrarCompra`.

## Versionado
Versión MENOR (0.2.0 a 0.3.0): funcionalidad nueva compatible.
