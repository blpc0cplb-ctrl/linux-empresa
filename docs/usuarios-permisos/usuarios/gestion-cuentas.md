# Modificación y gestión de cuentas

La administración de usuarios no termina con la creación de una cuenta. Durante la actividad laboral de un empleado puede ser necesario actualizar sus datos, modificar su contraseña o restringir temporalmente determinados métodos de acceso.

Linux proporciona diferentes herramientas para realizar estas operaciones sin necesidad de eliminar y volver a crear la cuenta.

## Modificación de la información del usuario

El comando `usermod` permite modificar las características de una cuenta existente.

En nuestro laboratorio actualizaremos la información descriptiva de Ana para incorporar su nombre completo.

```bash
sudo usermod -c "Ana Garcia" ana
getent passwd ana
```

![Modificación y comprobación de la información de Ana](../../imagenes/usuarios_permisos/usuarios/verificacionModificacionInfo.png)

La opción `-c` modifica el campo descriptivo GECOS.

Podemos comprobar que se ha actualizado dicho campo, mientras que el nombre de usuario, UID, GID, directorio personal y shell permanecen iguales.

### Principales opciones de usermod

| Opción | Función |
| :--- | :--- |
| `-c` | Modifica la información descriptiva. |
| `-l` | Modifica el nombre de usuario. |
| `-s` | Cambia la shell de inicio de sesión. |
| `-d` | Modifica la ruta del directorio personal. |
| `-g` | Cambia el grupo principal. |
| `-aG` | Añade el usuario a grupos secundarios sin eliminar los anteriores. |

!!! warning "Modificación de cuentas"

    Algunos cambios, como modificar el nombre de usuario o trasladar su directorio personal, requieren comprobaciones adicionales y pueden afectar al funcionamiento de sus aplicaciones.

    Antes de realizarlos, es recomendable cerrar las sesiones del usuario y revisar las consecuencias de la operación.

## Consulta del estado de la contraseña

El comando `passwd`, acompañado de la opción `-S`, permite consultar el estado de la contraseña de una cuenta.

```bash
sudo passwd -S ana
```

![Consulta del estado de la contraseña](../../imagenes/usuarios_permisos/usuarios/consultaEstadoContraseña.png)

La información obtenida se distribuye en siete campos:

| Campo | Resultado | Significado |
| :--- | :--- | :--- |
| Usuario | `ana` | Cuenta consultada. |
| Estado | `P` | Contraseña utilizable. |
| Último cambio | `2026-12-01` | Fecha del último cambio de contraseña. |
| Edad mínima | `0` | Días mínimos entre cambios. |
| Edad máxima | `99999` | Días máximos de validez. |
| Aviso | `7` | Días de aviso antes de la caducidad. |
| Inactividad | `-1` | Periodo de inactividad tras la caducidad deshabilitado. |

Los principales indicadores del estado de la contraseña son:

| Indicador | Significado |
| :---: | :--- |
| `P` | Contraseña utilizable. |
| `L` | Contraseña bloqueada (Locked). |
| `NP` | Sin contraseña establecida (No Password). |

Este procedimiento permite consultar información sobre la contraseña sin mostrarla ni exponer su hash.

## Consulta de la política de caducidad

El comando `chage` permite gestionar y consultar la información relacionada con la antigüedad y caducidad de las contraseñas.

Mediante la opción `-l` podemos consultar la configuración actual de una cuenta.

```bash
sudo chage -l ana
```

![Consulta de la política de caducidad](../../imagenes/usuarios_permisos/usuarios/consultaPoliticaCaducidad.png)

En nuestro laboratorio observamos que Ana no tiene establecida una caducidad efectiva para su contraseña ni una fecha de expiración para su cuenta.

!!! note "Caducidad de contraseña y de cuenta"

    La caducidad de una contraseña afecta a la validez de las credenciales utilizadas para la autenticación.

    La caducidad de una cuenta afecta a la vigencia de la propia cuenta y puede utilizarse, por ejemplo, para limitar el acceso de empleados temporales.

    Estas configuraciones deben ajustarse a las políticas de seguridad de cada organización.

## Cambio de contraseña

Un administrador puede establecer una nueva contraseña para una cuenta mediante el siguiente comando:

```bash
sudo passwd ana
```

![Cambio de contraseña de Ana](../../imagenes/usuarios_permisos/usuarios/cambioContraseña.png)

El sistema solicita introducir y confirmar la nueva contraseña.

Durante este procedimiento no se muestran caracteres en la terminal, como medida de protección frente a la observación directa.

!!! info "Cambio de la contraseña propia"

    Un usuario ordinario también puede modificar su propia contraseña ejecutando `passwd`, sin indicar un nombre de usuario y siguiendo las condiciones de autenticación y seguridad establecidas en el sistema.

## Bloqueo temporal de una contraseña

Imaginemos que es necesario restringir temporalmente la autenticación de Ana mediante contraseña.

Para realizar esta operación utilizaremos:

```bash
sudo passwd -l ana
sudo passwd -S ana
```

![Comprobación del estado tras bloquear la contraseña](../../imagenes/usuarios_permisos/usuarios/estadoContraseñaTrasBloqueo.png)

El indicador cambia de `P` a `L`, confirmando que la contraseña está bloqueada.

### Comprobación del acceso

Intentamos acceder nuevamente a la cuenta desde nuestro usuario habitual:

```bash
su - ana
```

![Intento de autenticación con la contraseña bloqueada](../../imagenes/usuarios_permisos/usuarios/intentoAccesoTrasBloqueoContraseña.png)

El sistema devuelve un fallo de autenticación, demostrando que la contraseña ya no permite acceder mediante este procedimiento.

!!! warning "Alcance del bloqueo"

    Bloquear una contraseña no equivale necesariamente a deshabilitar completamente una cuenta.

    Otros métodos de autenticación, como determinadas claves SSH, podrían continuar funcionando. Tampoco se finalizan automáticamente las sesiones que ya estén abiertas.

## Desbloqueo de la contraseña

Para restablecer la posibilidad de autenticación mediante la contraseña anterior, utilizamos:

```bash
sudo passwd -u ana
sudo passwd -S ana
su - ana
```

![Desbloqueo y comprobación del acceso](../../imagenes/usuarios_permisos/usuarios/desbloqueoContraseña.png)

El indicador vuelve al estado `P` y comprobamos que Ana puede autenticarse nuevamente.

```mermaid
flowchart TD
    A["Contraseña utilizable - P"] -->|passwd -l| B["Contraseña bloqueada - L"]
    B --> C["Fallo de autenticación mediante contraseña"]
    B -->|passwd -u| D["Contraseña utilizable - P"]
    D --> E["Autenticación disponible nuevamente"]
```

Durante este procedimiento se mantiene la cuenta de usuario, su directorio personal, sus archivos y sus identificadores.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `sudo usermod -c "Nombre" usuario` | Modificar la información descriptiva. |
| `sudo passwd -S usuario` | Consultar el estado de la contraseña. |
| `sudo chage -l usuario` | Consultar la información de caducidad. |
| `sudo passwd usuario` | Establecer una nueva contraseña. |
| `sudo passwd -l usuario` | Bloquear la contraseña. |
| `sudo passwd -u usuario` | Desbloquear la contraseña. |

[Continuar con la eliminación de cuentas y conservación de datos](eliminacion.md)