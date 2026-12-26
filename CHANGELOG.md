# Registro de cambios

| N.º | Fecha | Cambio | Tipo |
|-----|-------|--------|------|
| 1 | Octubre de 2026 | Documentación de requisitos funcionales y no funcionales | Avance |
| 2 | Octubre de 2026 | Incorporación de criterios de aceptación medibles a los requisitos | Ajuste |
| 3 | Octubre de 2026 | Elaboración de modelos UML (casos de uso, clases y secuencia) | Avance |
| 4 | Octubre de 2026 | Definición de la arquitectura y separación frontend/backend | Avance |
| 5 | Octubre de 2026 | Creación del tablero de GitHub Projects y registro de riesgos | Avance |
| 6 | Noviembre de 2026 | Aplicación del patrón Observer en el control de existencias (interfaz `ObservadorStock` y observadores `AlertaStockMinimo` y `RegistroMovimientos`) | Avance |
| 7 | Noviembre de 2026 | Modificación de `Producto.actualizarStock()` para notificar a los observadores cada vez que cambia el stock | Ajuste |
| 8 | Noviembre de 2026 | Publicación de la nota de versión v0.2.0 y adición de `.gitignore` para excluir `__pycache__/` | Avance |
| 9 | Noviembre de 2026 | Diseño y ejecución de 27 pruebas con pytest 9.2.0 (carpeta `tests/` y archivo `pytest.ini`) sobre el componente de control de existencias | Avance |
| 10 | Noviembre de 2026 | Corrección de cinco no conformidades en `Producto`: validación de cantidades y de stock inicial y mínimo, observadores repetidos y observadores que fallan | Ajuste |
| 11 | Noviembre de 2026 | Validación final: 27 pruebas aprobadas y demo sin cambios en su resultado | Avance |
| 12 | Noviembre de 2026 | Extracción de las validaciones de `Producto` al módulo `validaciones.py` | Ajuste |
| 13 | Noviembre de 2026 | Sustitución de `actualizarStock(cantidad, motivo)` por `registrarVenta(cantidad)` y `registrarCompra(cantidad)`, con migración de pruebas y demostración | Ajuste |
| 14 | Noviembre de 2026 | Ampliación de las pruebas de 27 a 30 y validación final con todas las pruebas aprobadas | Avance |
| 15 | Diciembre de 2026 | Incorporación del flujo de integración continua con GitHub Actions: pruebas, cobertura mínima del 95 % y métricas con radon en Python 3.12 y 3.14 | Avance |
| 16 | Diciembre de 2026 | Validación del tipo de observador en `Producto.agregarObservador()` (acción A3), con cuatro pruebas nuevas, integrada mediante el pull request #20 | Ajuste |
| 17 | Diciembre de 2026 | Documentación de la estrategia de ramas, commits y versionado (`CONTRIBUTING.md`) y plantilla de pull request, integradas mediante el pull request #21 | Avance |
| 18 | Diciembre de 2026 | Regla de protección de `main`: pull request obligatorio y verificaciones de integración continua en verde | Avance |
| 19 | Diciembre de 2026 | Operación `registrarDevolucion(cantidad)` en `Producto`, con seis pruebas nuevas, integrada mediante el pull request #22 | Avance |
| 20 | Diciembre de 2026 | Publicación de la versión v0.3.0 con su nota de versión | Avance |
