# NEEBLES Connect 1.0.9

Estado: compilacion y cierre fisico ELF certificados; aceptacion RuntimeLease pendiente.

Correcciones visuales sobre SSH multisesion:

- Icono + dibujado mediante QPainter.
- Padding explicito y dimensiones homologadas.
- Boton + visible exclusivamente en pestañas SSH de My Connect.
- Proteccion adicional contra activacion fuera del contexto SSH.
- Sin cambios en transporte, sesiones, credenciales o dependencias.

La funcionalidad SSH multisesion de 1.0.8 fue aprobada
por el usuario en Ryzen, con dos observaciones visuales.

X11 universal, Sunshine/Moonlight y Bridge Go quedan
fuera de esta version.

## Certificacion

Fuentes: `59aa96fab08e1e4084e84d5acabce7deadd00b5e`

- Pruebas estructurales: 34/34 PASS.
- QT: 89 objetos ELF, 0 faltantes. SHA-256 `aecb208e93f2511d3e8957c294c7c6e508505bc899ed234463b2bfefe4df4d21`.
- RUST: 4 objetos ELF, 0 faltantes. SHA-256 `4c2a6e3e6d722159b85aec2ea060881823cde1d5783ae26b9fd88ffe7b4422a1`.
