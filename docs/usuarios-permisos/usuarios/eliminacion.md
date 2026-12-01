# Eliminación de cuentas y conservación de datos

Cuando un empleado abandona una organización, su cuenta puede dejar de ser necesaria. Sin embargo, los documentos generados durante su actividad laboral pueden seguir siendo relevantes para la empresa.

Por ello, antes de eliminar una cuenta debemos valorar qué información es necesario conservar, quién será responsable de ella y qué recursos pueden eliminarse de forma segura.

## Preparación del escenario

En nuestro laboratorio utilizaremos la cuenta `temporal`, creada anteriormente para representar a un empleado con un contrato de duración determinada.

Desde esta cuenta hemos generado un documento de trabajo llamado `informe.txt`.

![Documento de trabajo del empleado temporal](../../imagenes/usuarios_permisos/usuarios/infoPruebaEmpTemporal.png)

Simularemos la finalización de su contrato, conservando la documentación que ha generado.

## Comprobaciones previas

Antes de eliminar una cuenta, debemos comprobar que no continúa realizando tareas en el sistema.

```bash
pgrep -a -u temporal
```

El comando `pgrep` permite localizar procesos en ejecución. La opción `-u` filtra los procesos por el usuario efectivo y `-a` muestra su identificador y línea de comandos.

Si no devuelve ningún resultado, no se han encontrado procesos con esa identidad efectiva.

También consultaremos la propiedad del documento antes de eliminar la cuenta:

```bash
sudo ls -l /home/temporal/informe.txt
sudo ls -ln /home/temporal/informe.txt
```

![Comparación de la propiedad mediante nombres e identificadores](../../imagenes/usuarios_permisos/usuarios/comrpobacionPropiedadEmpTemporal.png)

La opción `-n` permite mostrar los identificadores numéricos del propietario y del grupo en lugar de sus nombres.

En nuestro caso, ambos identificadores tienen asignado el valor 1002.

## Eliminación de una cuenta conservando sus archivos

En Debian podemos utilizar `deluser` para eliminar cuentas locales.

```bash
sudo deluser temporal
```

![Eliminación de la cuenta temporal](../../imagenes/usuarios_permisos/usuarios/eliminacionEmpTemporal.png)

Con la configuración predeterminada de esta herramienta, el directorio personal y sus documentos se conservan.

### Verificación de la eliminación

```bash
getent passwd temporal
id temporal
getent group temporal
```

![Comprobación de la eliminación del usuario y su grupo](../../imagenes/usuarios_permisos/usuarios/comprobacionEliminacionCuentaTemporal.png)

Los resultados confirman que el sistema ya no reconoce la cuenta `temporal` ni su grupo privado.

### Comprobación de los documentos conservados

```bash
sudo ls -ld /home/temporal
sudo ls -l /home/temporal/informe.txt
sudo cat /home/temporal/informe.txt
```

![Comprobación de la conservación de los datos](../../imagenes/usuarios_permisos/usuarios/comprobacionConservacionDatosEmpTemporal.png)

Aunque la cuenta ha desaparecido, tanto su directorio personal como el documento continúan existiendo.

Sin embargo, el sistema muestra ahora los identificadores numéricos del propietario y del grupo, puesto que ya no puede asociarlos con sus nombres anteriores.

| Elemento | Antes de la eliminación | Después de la eliminación |
| :--- | :--- | :--- |
| Cuenta | `temporal` | No existe |
| Grupo privado | `temporal` | No existe |
| Directorio personal | Existe | Conservado |
| Documento | Existe | Conservado |
| UID propietario | 1002 | 1002 |
| GID propietario | 1002 | 1002 |
| Permisos del documento | 664 | 664 |

## Archivos huérfanos

Cuando un archivo conserva un UID o GID que ya no corresponde a una identidad conocida por el sistema, puede quedar sin un usuario o grupo propietario reconocido.

Estos elementos suelen denominarse archivos huérfanos.

```mermaid
flowchart TD
    A["Usuario temporal - UID 1002"] --> B["Documento con propietario UID 1002"]
    A -->|Eliminación de la cuenta| C["Usuario inexistente"]
    B --> D["Documento conservado con UID 1002"]
    C -.->|Sin identidad asociada| D
```

### Localización de elementos huérfanos

Mediante el comando `find` podemos localizar estos elementos dentro de una ruta determinada.

```bash
sudo find /home/temporal -nouser -ls
sudo find /home/temporal -nogroup -ls
```

![Localización de archivos y directorios huérfanos](../../imagenes/usuarios_permisos/usuarios/localizacionElementosHuerfanos.png)

| Opción | Función |
| :--- | :--- |
| `-nouser` | Localiza elementos sin un usuario propietario reconocido. |
| `-nogroup` | Localiza elementos sin un grupo propietario reconocido. |
| `-ls` | Muestra información detallada de los elementos encontrados. |

En nuestro laboratorio encontramos tanto el documento de trabajo como otros archivos y directorios que pertenecían al antiguo empleado.

!!! warning "Reutilización de identificadores"

    Si posteriormente se asigna el mismo UID o GID a otra cuenta o grupo, estos podrían adquirir acceso a los archivos conservados, dependiendo de sus permisos y de los directorios que los contienen.

    Por este motivo, es importante revisar y reasignar la propiedad de los recursos tras la baja de un empleado.

## Reasignación de la propiedad

Para conservar la documentación bajo la responsabilidad del administrador del laboratorio, transferiremos la propiedad de los archivos al usuario `migration`.

```bash
sudo chown -R migration:migration /home/temporal
```

![Reasignación de la propiedad del directorio](../../imagenes/usuarios_permisos/usuarios/reasignacionPropiedad.png)

El comando `chown` permite modificar la propiedad de los archivos y directorios.

La opción `-R` aplica el cambio de forma recursiva y la expresión `migration:migration` establece el nuevo usuario propietario y grupo propietario.

### Comprobación de la nueva propiedad

```bash
ls -ld /home/temporal
ls -l /home/temporal/informe.txt
ls -ln /home/temporal/informe.txt
```

![Comprobación de la nueva propiedad](../../imagenes/usuarios_permisos/usuarios/comprobacionNuevaPropiedad.png)

Los resultados muestran que tanto el directorio como el documento tienen ahora asociados el UID y GID 1000, correspondientes a `migration`.

También podemos comprobar conjuntamente la existencia de elementos sin propietario o grupo reconocido:

```bash
sudo find /home/temporal \( -nouser -o -nogroup \) -ls
```

![Comprobación de elementos huérfanos](../../imagenes/usuarios_permisos/usuarios/comprobacionElemHuerfanoInexistente.png)

La ausencia de resultados indica que no se han encontrado elementos huérfanos dentro de la ruta examinada.

## Archivo de la documentación empresarial

Una vez reasignada la propiedad, trasladaremos los datos conservados a una ubicación destinada al archivo de documentación de antiguos empleados.

```bash
mkdir -p ~/archivo-empleados
sudo mv /home/temporal /home/migration/archivo-empleados/
```

Posteriormente comprobamos su nueva ubicación y contenido:

```bash
ls -ld ~/archivo-empleados/temporal
ls -l ~/archivo-empleados/temporal/informe.txt
cat ~/archivo-empleados/temporal/informe.txt
```

![Archivo y comprobación de la documentación conservada](../../imagenes/usuarios_permisos/usuarios/ArchivarDirectEmpTemporal.png)

La estructura resultante es la siguiente:

```text
/home/migration/
└── archivo-empleados/
    └── temporal/
        └── informe.txt
```

!!! info "Conservación de datos en la empresa"

    En este laboratorio hemos utilizado el directorio personal del administrador para simplificar el procedimiento.

    En una organización real, la documentación debería trasladarse a un almacenamiento corporativo protegido, aplicando las correspondientes políticas de acceso, conservación de datos y copias de seguridad.

## Eliminación de una cuenta y su directorio personal

En determinadas situaciones puede ser necesario eliminar tanto la cuenta como los archivos contenidos en su directorio personal.

Para comprobar este procedimiento crearemos una cuenta independiente de laboratorio.

```bash
sudo adduser prueba-baja
```

![Creación de una cuenta de prueba](../../imagenes/usuarios_permisos/usuarios/creacionCuentaPrueba.png)

Desde esta cuenta generamos un documento prescindible:

```bash
su - prueba-baja
echo "Documento prescindible de laboratorio" > prueba.txt
ls -l prueba.txt
exit
```

![Creación de un documento prescindible](../../imagenes/usuarios_permisos/usuarios/creacionDocumentoPrueba.png)

### Comprobaciones previas

```bash
pgrep -a -u prueba-baja
getent passwd prueba-baja
sudo ls -la /home/prueba-baja
```

![Comprobaciones previas a la eliminación de la cuenta](../../imagenes/usuarios_permisos/usuarios/comprobacionUsPrueba.png)

En nuestro laboratorio observamos dos situaciones relevantes:

- Algunos servicios asociados al usuario pueden permanecer activos durante cierto tiempo después de finalizar su shell.
- La nueva cuenta ha recibido el UID y GID 1002, anteriormente asignados al empleado `temporal`.

Este segundo resultado demuestra que los identificadores numéricos pueden reutilizarse tras la eliminación de una cuenta.

!!! note "Procesos asociados al usuario"

    Antes de eliminar una cuenta, es recomendable comprobar nuevamente sus procesos y sesiones activas. Si fuera necesario, deberán finalizarse de forma controlada.

### Eliminación definitiva

La opción `--remove-home` permite solicitar la eliminación de la cuenta junto con su directorio personal y su buzón de correo local, si existe.

```bash
sudo deluser --remove-home prueba-baja
```

Comprobamos posteriormente el resultado:

```bash
getent passwd prueba-baja
getent group prueba-baja
ls -ld /home/prueba-baja
```

![Eliminación y comprobación de la cuenta de prueba](../../imagenes/usuarios_permisos/usuarios/eliminacionCuentaPrueba.png)

Los resultados confirman que la cuenta, su grupo privado y su directorio personal ya no existen.

!!! danger "Eliminación de información"

    La opción `--remove-home` elimina los archivos contenidos en el directorio personal.

    Antes de utilizarla, debemos comprobar que no existe información que sea necesario conservar.

    Este procedimiento no garantiza la eliminación de otros archivos del usuario repartidos por diferentes ubicaciones del sistema.

## Comparación de los procedimientos

| Característica | `deluser usuario` | `deluser --remove-home usuario` |
| :--- | :--- | :--- |
| Elimina la cuenta | Sí | Sí |
| Conserva el directorio personal | Por defecto, sí | No |
| Conserva los documentos del home | Por defecto, sí | No |
| Puede dejar archivos huérfanos | Sí | Sí, fuera del home |
| Requiere revisar los datos previamente | Sí | Sí |

## Buenas prácticas en la baja de empleados

```mermaid
flowchart TD
    A["Baja del empleado"] --> B["Revisar sesiones y procesos"]
    B --> C["Identificar información que debe conservarse"]
    C --> D["Transferir y proteger los datos necesarios"]
    D --> E["Eliminar la cuenta"]
    E --> F["Verificar la eliminación y revisar la propiedad"]
```

La eliminación de una cuenta debe entenderse como parte de un procedimiento de administración y seguridad, y no únicamente como la ejecución de un comando.

Una gestión adecuada de las bajas permite proteger la información empresarial y evitar accesos indebidos relacionados con la reutilización de identificadores.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `pgrep -a -u usuario` | Consultar procesos asociados al usuario efectivo. |
| `sudo deluser usuario` | Eliminar una cuenta local. |
| `sudo deluser --remove-home usuario` | Eliminar la cuenta y su directorio personal. |
| `ls -ln archivo` | Consultar la propiedad mediante UID y GID. |
| `find ruta -nouser -ls` | Localizar elementos sin usuario propietario reconocido. |
| `find ruta -nogroup -ls` | Localizar elementos sin grupo propietario reconocido. |
| `sudo chown -R usuario:grupo ruta` | Reasignar la propiedad de forma recursiva. |

[Volver a la gestión de usuarios locales](index.md)