# Permisos de archivos y directorios

Los permisos permiten controlar las operaciones que pueden realizar los usuarios sobre los recursos del sistema.

En un entorno empresarial, su correcta configuración resulta fundamental para proteger la información confidencial, facilitar la colaboración entre empleados y evitar modificaciones no autorizadas.

## Tipos de permisos

Linux utiliza tres permisos básicos: lectura, escritura y ejecución.

| Permiso | Símbolo | Valor octal | En archivos | En directorios |
| :--- | :---: | :---: | :--- | :--- |
| Lectura | `r` | 4 | Consultar el contenido. | Listar los nombres de los elementos. |
| Escritura | `w` | 2 | Modificar el contenido. | Crear, eliminar o renombrar elementos, normalmente junto con el permiso de ejecución. |
| Ejecución | `x` | 1 | Ejecutar el archivo como programa. | Atravesar el directorio y acceder a sus elementos. |

Estos permisos se organizan en tres categorías:

- Usuario propietario (`u`).
- Grupo propietario (`g`).
- Otros usuarios (`o`).

## Interpretación de los permisos

Al ejecutar `ls -l`, podemos consultar los permisos mediante una representación simbólica.

Por ejemplo:

```text
drwxrwx---
```

| Fragmento | Significado |
| :---: | :--- |
| `d` | El elemento es un directorio. |
| `rwx` | Permisos del usuario propietario. |
| `rwx` | Permisos del grupo propietario. |
| `---` | Otros usuarios no disponen de permisos. |

En los archivos ordinarios, el primer carácter se representa mediante `-`, mientras que en los directorios aparece `d`.

## Notación octal

Los permisos también pueden representarse mediante valores numéricos.

Cada conjunto se obtiene combinando los valores de lectura (4), escritura (2) y ejecución (1).

| Valor | Representación | Permisos |
| :---: | :---: | :--- |
| 0 | `---` | Ninguno. |
| 1 | `--x` | Ejecución. |
| 2 | `-w-` | Escritura. |
| 3 | `-wx` | Escritura y ejecución. |
| 4 | `r--` | Lectura. |
| 5 | `r-x` | Lectura y ejecución. |
| 6 | `rw-` | Lectura y escritura. |
| 7 | `rwx` | Lectura, escritura y ejecución. |

Por ejemplo, los permisos `770` proporcionan todos los permisos al propietario y al grupo propietario, mientras que los demás usuarios no disponen de ninguno.

## Configuración de los permisos departamentales

El comando `chmod` (Change Mode) permite modificar los permisos de archivos y directorios.

En nuestra estructura empresarial asignaremos permisos `770` a los directorios departamentales y `775` al directorio común.

```bash
sudo chmod 770 /srv/migration/administracion
sudo chmod 770 /srv/migration/soporte
sudo chmod 770 /srv/migration/rrhh
sudo chmod 775 /srv/migration/comun
ls -l /srv/migration
```

![Configuración de permisos departamentales](../imagenes/usuarios_permisos/propiedad_permisos/configPermisosOctal.png)

La configuración obtenida es la siguiente:

| Directorio | Permisos | Propietario | Grupo | Otros |
| :--- | :---: | :---: | :---: | :---: |
| Administración | 770 | rwx | rwx | --- |
| Soporte | 770 | rwx | rwx | --- |
| Recursos Humanos | 770 | rwx | rwx | --- |
| Común | 775 | rwx | rwx | r-x |

De esta forma, los directorios departamentales quedan restringidos a sus propietarios y miembros del grupo correspondiente, mientras que el directorio común permite también su consulta y acceso por otros usuarios ordinarios.

## Comprobación de accesos

### Acceso autorizado

Para verificar el funcionamiento de los permisos, accederemos con la cuenta `blanca`, perteneciente al departamento de Administración.

```bash
su - blanca
cd /srv/migration/administracion
pwd
echo "Informe interno de administracion" > informe.txt
ls -l informe.txt
cat informe.txt
```

![Acceso autorizado y creación de un informe](../imagenes/usuarios_permisos/propiedad_permisos/comprobacionAccesoAutorizado.png)

Los resultados confirman que la empleada puede acceder a su departamento, crear documentos y consultar su contenido.

### Acceso denegado y utilización del directorio común

Desde la misma cuenta intentaremos acceder a otros departamentos.

```bash
ls /srv/migration/rrhh
cd /srv/migration/soporte
```

Posteriormente, accederemos al espacio común:

```bash
cd /srv/migration/comun
touch documento_compartido.txt
ls -l documento_compartido.txt
```

![Comprobación de accesos autorizados y denegados](../imagenes/usuarios_permisos/propiedad_permisos/comprobacionAccesoNoAutorizado.png)

Observamos que Linux deniega el acceso a Recursos Humanos y Soporte, pero permite crear documentos en el directorio común gracias a la pertenencia de `blanca` al grupo `users`.

La siguiente tabla representa el acceso previsto según los grupos y permisos configurados:

| Usuario | Administración | Soporte | RRHH | Común |
| :--- | :---: | :---: | :---: | :---: |
| blanca | Sí | No | No | Sí |
| alberto | No | Sí | No | Sí |
| ana | No | No | Sí | Sí |

La comprobación práctica se ha realizado desde la cuenta `blanca`.

!!! info "Permisos de directorios y archivos"

    Poder acceder a un directorio no implica necesariamente poder leer o modificar todos sus documentos.

    Cada archivo dispone de sus propios permisos. También deben tenerse en cuenta los permisos de los directorios que permiten llegar hasta él.

## Modificación de permisos de archivos

Regresamos a nuestra cuenta administrativa mediante `exit`.

Configuraremos el informe de Administración con permisos `640`.

```bash
sudo chmod 640 /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Asignación de permisos octales a un documento](../imagenes/usuarios_permisos/propiedad_permisos/modificacionPermisosSimbolicos.png)

El propietario dispone de lectura y escritura, el grupo propietario únicamente de lectura y los demás usuarios no tienen permisos.

### Notación simbólica

Además de la representación octal, `chmod` permite modificar permisos mediante símbolos.

| Símbolo | Función |
| :---: | :--- |
| `u` | Usuario propietario. |
| `g` | Grupo propietario. |
| `o` | Otros usuarios. |
| `a` | Todas las categorías. |
| `+` | Añadir permisos. |
| `-` | Retirar permisos. |
| `=` | Establecer permisos concretos. |

Añadiremos temporalmente el permiso de escritura al grupo propietario.

```bash
sudo chmod g+w /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Adición del permiso de escritura al grupo](../imagenes/usuarios_permisos/propiedad_permisos/añadirEscrituraGrupo.png)

Posteriormente retiraremos ese permiso.

```bash
sudo chmod g-w /srv/migration/administracion/informe.txt
sudo ls -l /srv/migration/administracion/informe.txt
```

![Retirada del permiso de escritura al grupo](../imagenes/usuarios_permisos/propiedad_permisos/retirarEscrituraGrupo.png)

La secuencia realizada puede representarse de la siguiente manera:

```mermaid
flowchart TD
    A["640 - rw-r-----"] -->|chmod g+w| B["660 - rw-rw----"]
    B -->|chmod g-w| C["640 - rw-r-----"]
```

Durante esta demostración, el grupo propietario del informe era todavía `blanca`. Posteriormente lo hemos reasignado al grupo `administracion`, tal como se explica en el apartado de [propiedad de archivos y directorios](propiedad.md).

## Permisos iniciales y umask

La máscara `umask` interviene en la asignación de permisos al crear nuevos archivos y directorios.

Podemos consultar su valor mediante:

```bash
umask
umask -S
```

![Consulta de la máscara de permisos](../imagenes/usuarios_permisos/propiedad_permisos/consultaUmask.png)

En la sesión de nuestro usuario `migration`, obtenemos el valor `0002`, que elimina el permiso de escritura para otros usuarios de los permisos solicitados inicialmente.

| Tipo de recurso | Permisos base habituales | Resultado con umask 0002 |
| :--- | :---: | :---: |
| Archivo ordinario | 666 | 664 |
| Directorio | 777 | 775 |

Este comportamiento es coherente con los permisos iniciales observados en los documentos creados durante nuestras prácticas.

!!! note "Alcance de umask"

    La máscara actúa durante la creación de nuevos recursos y no modifica los permisos de los archivos existentes.

    Los permisos resultantes también dependen de los permisos solicitados por la aplicación que crea el recurso.

## Permisos especiales

Además de los permisos básicos de lectura, escritura y ejecución, Linux dispone de permisos especiales que permiten controlar determinados comportamientos de los archivos y directorios.

Estos mecanismos resultan especialmente útiles en entornos donde varios usuarios trabajan sobre recursos compartidos.

| Permiso | Notación simbólica | Valor octal | Función |
| :--- | :---: | :---: | :--- |
| SUID | `u+s` | 4000 | Permite ejecutar determinados archivos binarios con la identidad efectiva de su propietario. |
| SGID | `g+s` | 2000 | En directorios, permite que los nuevos elementos hereden el grupo propietario del directorio. |
| Sticky Bit | `+t` | 1000 | En directorios compartidos, restringe la eliminación y el renombrado de elementos por otros usuarios. |

### SGID en directorios departamentales

En los directorios compartidos de Migration puede resultar útil que los nuevos documentos hereden automáticamente el grupo correspondiente al departamento.

Por ejemplo, podríamos aplicar SGID al directorio de Administración:

```bash
sudo chmod g+s /srv/migration/administracion
```

El equivalente mediante notación octal, conservando los permisos 770, sería:

```bash
sudo chmod 2770 /srv/migration/administracion
```

Al consultar los permisos, podríamos obtener una representación como la siguiente:

```text
drwxrws---
```

La letra `s` indica que se encuentra establecido SGID junto con el permiso de ejecución del grupo.

### Sticky Bit en directorios compartidos

En un directorio donde varios empleados tienen permiso de escritura, Sticky Bit permite restringir la eliminación y el renombrado de los elementos.

Por ejemplo:

```bash
sudo chmod +t /srv/migration/comun
```

Con este permiso, generalmente solo podrán eliminar o renombrar un elemento su propietario, el propietario del directorio o un usuario con los privilegios correspondientes.

Un ejemplo habitual del sistema Linux es el directorio `/tmp`, que permite almacenar archivos temporales de diferentes usuarios.

!!! note "Protección de los archivos compartidos"

    Sticky Bit restringe determinadas operaciones sobre los elementos del directorio, pero no impide modificar el contenido de un archivo si sus propios permisos permiten hacerlo.

!!! warning "Alcance de los ejemplos"

    Estos permisos especiales constituyen posibles ampliaciones de la configuración departamental.

    No se han aplicado durante las comprobaciones prácticas anteriores, por lo que las capturas del laboratorio mantienen los permisos originalmente configurados.

## Buenas prácticas empresariales

- Aplicar únicamente los permisos necesarios para cada empleado.
- Organizar los accesos mediante grupos departamentales.
- Proteger especialmente los recursos que contienen información confidencial.
- Comprobar los accesos desde cuentas ordinarias.
- Evitar conceder permisos `777` indiscriminadamente.
- Revisar la propiedad de los documentos junto con sus permisos.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `ls -l` | Consultar los permisos y la propiedad. |
| `chmod 770 directorio` | Establecer permisos mediante notación octal. |
| `chmod g+w archivo` | Añadir escritura al grupo propietario. |
| `chmod g-w archivo` | Retirar escritura al grupo propietario. |
| `umask` | Consultar la máscara en formato octal. |
| `umask -S` | Consultar la máscara en formato simbólico. |

[Continuar con los privilegios administrativos](privilegios.md)