# Organización del sistema de archivos

Linux organiza los archivos y directorios mediante una **estructura jerárquica en forma de árbol**, en la que todos los elementos parten de un único directorio principal, denominado **directorio raíz**, representado mediante el símbolo `/`.

A diferencia de Windows, donde habitualmente encontramos unidades identificadas mediante letras como `C:\` o `D:\`, Linux integra los distintos sistemas de archivos dentro de una misma estructura de directorios.

Por ejemplo, los documentos personales de un empleado podrían encontrarse en la siguiente ubicación:

`/home/empleado/Documentos/informe.txt`

Esta ruta indica que el archivo `informe.txt` se encuentra dentro de la carpeta `Documentos`, situada en el directorio personal del usuario `empleado`.

## Estructura principal de directorios
En Linux, los directorios tienen funciones específicas. Su organización sigue habitualmente las recomendaciones del estándar **FHS (Filesystem Hierarchy Standard)**, que establece criterios para distribuir los archivos del sistema.
Puede consultarse la [especificación del Filesystem Hierarchy Standard](https://refspecs.linuxfoundation.org/fhs.shtml) para ampliar la información sobre la organización de los directorios del sistema.


### Ejemplo de jerarquía de directorios

El siguiente diagrama representa una parte de la estructura de directorios de Linux y muestra cómo se organizan algunas ubicaciones habituales.

```mermaid
flowchart TD
    R["/ (raíz)"] --> H["/home"]
    R --> E["/etc"]
    R --> V["/var"]
    R --> U["/usr"]

    H --> P["/home/empleado"]
    P --> D["Documentos"]
    V --> L["/var/log"]
```

*Figura 1. Representación simplificada de la jerarquía de directorios de Linux.*


Algunos de los directorios más importantes son:

| Directorio | Función principal |
| :--- | :--- |
| `/` | Directorio raíz del que parte toda la estructura. |
| `/home` | Contiene habitualmente los directorios personales de los usuarios. |
| `/root` | Directorio personal del superusuario `root`. |
| `/etc` | Almacena archivos de configuración del sistema y sus servicios. |
| `/usr` | Contiene numerosas aplicaciones, bibliotecas y recursos del sistema. |
| `/var` | Almacena datos variables, como registros, cachés y otros archivos utilizados por servicios. |
| `/tmp` | Se utiliza para almacenar archivos temporales. |
| `/boot` | Contiene archivos necesarios para el proceso de arranque. |
| `/dev` | Proporciona archivos especiales que representan dispositivos. |
| `/proc` | Ofrece información sobre procesos y el estado del sistema mediante un sistema de archivos virtual. |
| `/mnt` | Se utiliza habitualmente como punto de montaje temporal. |
| `/media` | Suele emplearse para montar medios extraíbles, como memorias USB. |

!!! info "¿Qué significa montar un dispositivo?"

    En Linux, **montar** un sistema de archivos significa hacerlo accesible desde un directorio de la estructura existente.

    Por ejemplo, al conectar una memoria USB, su contenido puede aparecer dentro de `/media`, sin necesidad de asignarle una letra de unidad como ocurre habitualmente en Windows.

    La ubicación concreta depende de la distribución y de cómo esté configurado el sistema.

!!! note "¿Son iguales todos los sistemas Linux?"

    No necesariamente. Aunque muchas distribuciones siguen el estándar FHS, pueden existir diferencias en su organización.

    Por ejemplo, en distribuciones modernas como Ubuntu y Debian, directorios tradicionales como `/bin` pueden ser enlaces simbólicos a ubicaciones dentro de `/usr`.

## Rutas absolutas y relativas

Para localizar archivos y directorios, Linux utiliza **rutas**, que indican su ubicación dentro del sistema.

Existen dos tipos principales:

- **Ruta absoluta:** indica la ubicación completa de un archivo o directorio desde la raíz `/`. Por ejemplo, `/home/empleado/Documentos/informe.txt`.

- **Ruta relativa:** indica una ubicación tomando como referencia el directorio de trabajo actual. Por ejemplo, si nos encontramos en `/home/empleado`, podemos utilizar `Documentos/informe.txt` para acceder al mismo archivo.

También existen algunos símbolos utilizados habitualmente en las rutas:

| Símbolo | Significado |
| :---: | :--- |
| `/` | Representa el directorio raíz y separa los componentes de una ruta. |
| `.` | Representa el directorio actual. |
| `..` | Representa el directorio superior o padre. |
| `~` | En Bash, se expande habitualmente al directorio personal del usuario actual. |

!!! tip "Diferencia entre / y /root"

    Aunque sus nombres puedan resultar confusos, no son lo mismo:

    - `/` es el directorio raíz de toda la estructura.
    - `/root` es el directorio personal del superusuario `root`.

    También conviene recordar que Linux distingue generalmente entre mayúsculas y minúsculas en los nombres de archivos. Por ejemplo, `Informe.txt` e `informe.txt` pueden ser dos archivos diferentes.

## Primer contacto con la estructura de Linux
Podemos utilizar algunos comandos sencillos para reconocer cómo están organizados los directorios.

```bash title="Explorar la estructura de directorios" linenums="1"
pwd
ls /
cd ~
pwd
```

Estos comandos permiten:

1. Consultar el directorio en el que nos encontramos mediante `pwd`.
2. Mostrar el contenido del directorio raíz con `ls /`.
3. Acceder a nuestro directorio personal mediante `cd ~`.
4. Comprobar la nueva ubicación ejecutando nuevamente `pwd`.

Los comandos de este ejemplo no modifican archivos ni configuraciones del sistema.

??? question "Ejercicio: interpretar una ruta"

    Observa la siguiente ruta:

    `/home/empleado/proyectos/informe.txt`

    **¿Cuál es el directorio personal del usuario? ¿Dónde se encuentra el archivo?**

    **Solución:**

    - El directorio personal es `/home/empleado`.
    - El archivo se llama `informe.txt`.
    - Está almacenado dentro de la carpeta `proyectos`, situada en el directorio personal del empleado.

!!! warning "Precaución al trabajar con directorios del sistema"

    Muchos directorios contienen archivos necesarios para el funcionamiento de Linux.

    Antes de modificar, mover o eliminar archivos fuera del directorio personal, debemos conocer su función y comprobar que disponemos de los permisos adecuados.

    Una modificación incorrecta en determinadas ubicaciones, como `/etc` o `/boot`, podría provocar problemas de funcionamiento.

[Continuar con los primeros pasos en Linux](../primeros-pasos/index.md)