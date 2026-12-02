# Propiedad de archivos y directorios

En Linux, cada archivo y directorio tiene asociado un usuario propietario y un grupo propietario. Esta información permite establecer diferentes condiciones de acceso a los recursos del sistema.

En un entorno empresarial, la propiedad facilita la organización de los documentos según los departamentos y las responsabilidades de los empleados.

## Creación de una estructura empresarial

En nuestro laboratorio crearemos una estructura de directorios que represente los recursos internos de Migration.

Utilizaremos `/srv/migration` como ubicación de referencia para los datos empresariales.

```bash
sudo mkdir -p /srv/migration/{administracion,soporte,rrhh,comun}
ls -ld /srv/migration
ls -l /srv/migration
```

![Creación y propiedad inicial de los directorios](../imagenes/usuarios_permisos/propiedad_permisos/creacionEstructEmpresarial.png)

Inicialmente, los directorios pertenecen al usuario y al grupo `root`, puesto que los hemos creado utilizando privilegios administrativos mediante `sudo`.

La estructura representa cuatro espacios de trabajo:

```mermaid
flowchart TD
    A["/srv/migration"] --> B["administracion"]
    A --> C["soporte"]
    A --> D["rrhh"]
    A --> E["comun"]
```

## Modificación de la propiedad mediante chown

El comando `chown` (Change Owner) permite modificar el usuario propietario de un recurso y, opcionalmente, su grupo propietario.

Su sintaxis básica es:

```bash
chown usuario:grupo recurso
```

Asignaremos cada directorio departamental al empleado y al grupo correspondiente.

```bash
sudo chown blanca:administracion /srv/migration/administracion
sudo chown alberto:soporte /srv/migration/soporte
sudo chown ana:rrhh /srv/migration/rrhh
ls -l /srv/migration
```

![Asignación de propietarios y grupos departamentales](../imagenes/usuarios_permisos/propiedad_permisos/asignacionPropietariosGrupos.png)

Los resultados muestran que cada directorio tiene ahora asignado un usuario propietario y un grupo relacionado con su departamento.

!!! note "Propiedad recursiva"

    La opción `-R` permite aplicar los cambios de propiedad de forma recursiva sobre un directorio y su contenido.

    Ya hemos utilizado esta opción durante la [eliminación de cuentas y conservación de datos](usuarios/eliminacion.md).

## Modificación del grupo mediante chgrp

Cuando únicamente necesitamos modificar el grupo propietario, podemos utilizar el comando `chgrp` (Change Group).

En el directorio común mantendremos a `root` como propietario y asignaremos el grupo `users`.

```bash
sudo chgrp users /srv/migration/comun
ls -ld /srv/migration/comun
```

![Modificación del grupo propietario del directorio común](../imagenes/usuarios_permisos/propiedad_permisos/modificarGrupo.png)

La distribución de propietarios queda establecida de la siguiente manera:

| Directorio | Usuario propietario | Grupo propietario |
| :--- | :--- | :--- |
| `administracion` | blanca | administracion |
| `soporte` | alberto | soporte |
| `rrhh` | ana | rrhh |
| `comun` | root | users |

## Consulta detallada mediante stat

El comando `stat` permite consultar información detallada sobre los metadatos de un archivo o directorio.

```bash
stat /srv/migration/administracion
```

![Consulta detallada de los metadatos del directorio](../imagenes/usuarios_permisos/propiedad_permisos/consultaInfoDetallada.png)

Entre los datos obtenidos podemos identificar:

| Campo | Resultado | Significado |
| :--- | :--- | :--- |
| UID | 1004 (blanca) | Identificador del usuario propietario. |
| GID | 1005 (administracion) | Identificador del grupo propietario. |
| Permisos | 0755 | Permisos existentes en el momento de la consulta. |
| Inodo | 1308163 | Identificador del elemento dentro del sistema de archivos. |
| Tamaño | 4096 bytes | Tamaño del propio directorio. |

También se muestran diferentes marcas temporales relacionadas con el acceso, la modificación, los cambios de metadatos y la creación del recurso.

## Propiedad de los nuevos documentos

Al crear un archivo, Linux asigna su propiedad de acuerdo con la identidad del proceso que lo genera y la configuración del directorio.

Durante nuestras prácticas hemos observado que los documentos creados por `blanca` tienen inicialmente como grupo propietario su grupo privado, también denominado `blanca`.

Para asociarlos a los grupos empresariales correspondientes, utilizaremos:

```bash
sudo chgrp administracion /srv/migration/administracion/informe.txt
sudo chgrp users /srv/migration/comun/documento_compartido.txt
```

Comprobamos posteriormente los cambios:

```bash
sudo ls -l /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/comun/documento_compartido.txt
```

![Comprobación de los grupos propietarios de los documentos](../imagenes/usuarios_permisos/propiedad_permisos/correcionGrupoPropietario.png)

Los documentos quedan asociados a los grupos empresariales correspondientes, manteniendo su usuario propietario.

!!! info "Herencia del grupo propietario"

    Linux permite configurar directorios colaborativos mediante el permiso especial SGID, facilitando que los nuevos archivos hereden el grupo propietario del directorio.

    En nuestro laboratorio hemos realizado esta asignación manualmente mediante `chgrp`.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `ls -l` | Consultar la propiedad y los permisos. |
| `ls -ln` | Mostrar los identificadores numéricos UID y GID. |
| `chown usuario recurso` | Modificar el usuario propietario. |
| `chown usuario:grupo recurso` | Modificar usuario y grupo propietario. |
| `chown -R` | Aplicar cambios de propiedad recursivamente. |
| `chgrp grupo recurso` | Modificar el grupo propietario. |
| `stat recurso` | Consultar información detallada del recurso. |

[Continuar con la gestión de permisos](permisos.md)