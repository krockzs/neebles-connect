# NEEBLES Connect 1.0.8

Estado: compilacion y cierre fisico ELF certificados; aceptacion RuntimeLease pendiente.

- SSH multisesion independiente por equipo.
- Instancias adicionales exclusivamente volatiles.
- Controles contextuales por instancia.
- Stop principal desconecta sin eliminar pestaña.
- Stop adicional y X cierran conexion y pestaña.
- Portapapeles contextual SSH/VNC.
- Ctrl+C contextual y Ctrl+V.
- Sin nuevas dependencias.
- RootFS, Secrets, Boss y Esbirro intactos.

## Certificacion de artefactos

Fuentes: `951d226c9e4861718259d8c91cb2a0a18b6306f0`

- Pruebas estructurales: 33/33 PASS.
- QT: 89 objetos ELF, 0 faltantes, SHA-256 `7712e18b6266efa493a1650ad1d2bbc2d9799b50911956f38ac32aeba4e6b543`.
- RUST: 4 objetos ELF, 0 faltantes, SHA-256 `d44d57269e5b7e10318480f1d6c633fb7bc4361947dd9365229476bee1e669d9`.

X11 universal, Sunshine/Moonlight y Bridge Go quedan fuera de esta version.
