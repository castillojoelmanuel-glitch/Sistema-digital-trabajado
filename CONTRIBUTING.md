# Guía de contribución y gestión de configuración

Este documento define cómo se organizan las ramas, los commits y las versiones del proyecto.

## Estrategia de ramas (GitHub Flow adaptado)

| Rama | Propósito | Reglas |
|---|---|---|
| `main` | Versión estable del sistema | Protegida: solo recibe cambios mediante pull request con la integración continua en verde |
| `feature/<descripción>` | Nuevas funcionalidades | Se crea desde `main`; vida corta |
| `fix/<descripción>` | Corrección de defectos | Se crea desde `main`; vida corta |
| `docs/<descripción>` | Cambios de documentación | Se crea desde `main`; vida corta |
| `mejora/<descripción>` | Mejoras estructurales o de calidad | Se crea desde `main`; vida corta |

Las ramas de trabajo se eliminan después de la fusión.

## Mensajes de commit

Formato: `tipo: descripción breve`

Tipos: `feat` (funcionalidad nueva), `fix` (corrección), `test` (pruebas), `docs` (documentación), `refactor` (reestructuración sin cambio de comportamiento), `ci` (integración continua) y `chore` (mantenimiento).

Ejemplos:
- `test: agregar pruebas de registrarDevolucion`
- `feat: agregar registrarDevolucion a Producto`

## Proceso de integración

1. Crear una rama desde `main` con el prefijo que corresponda.
2. Hacer commits pequeños con mensajes descriptivos.
3. Abrir un pull request hacia `main` y completar la plantilla.
4. Esperar a que la integración continua termine en verde (pruebas, cobertura mínima del 95 % y métricas).
5. Revisar el código con la lista de verificación de la plantilla.
6. Fusionar con un commit de fusión, para conservar el historial, y eliminar la rama.

## Versionado

Se usa versionado semántico `vMAYOR.MENOR.PARCHE`:

- MAYOR: cambios que rompen la compatibilidad de la interfaz.
- MENOR: funcionalidades nuevas compatibles.
- PARCHE: correcciones.

Mientras el sistema esté en la serie 0.x, un cambio de interfaz incrementa el número MENOR.

Cada versión se identifica con una etiqueta y una publicación (*release*) en GitHub, y se documenta en `CHANGELOG.md` y en `nota-version-vX.Y.Z.md`.
