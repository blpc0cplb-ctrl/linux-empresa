# Introducción a Linux
Linux es un sistema operativo de código abierto ampliamente utilizado en ordenadores personales, servidores y otros dispositivos. Permite gestionar los recursos del equipo, ejecutar aplicaciones y facilitar la interacción entre el usuario y el hardware.

Aunque habitualmente hablamos de Linux como un sistema operativo completo, técnicamente Linux es su **núcleo o kernel**. Este componente se encarga de gestionar recursos fundamentales, como el procesador, la memoria, los dispositivos y la comunicación entre el hardware y los programas.

Para disponer de un sistema operativo funcional, el núcleo se combina con otras herramientas y aplicaciones. Este conjunto se distribuye habitualmente mediante las llamadas **distribuciones de Linux**, como Ubuntu, Debian o Fedora.

Al igual que Windows, Linux puede utilizarse mediante una **interfaz gráfica**, con ventanas, carpetas y aplicaciones. Sin embargo, también ofrece una potente **interfaz de línea de comandos**, que permite realizar tareas de configuración, mantenimiento y administración desde la terminal.

Una de sus principales características es que su código fuente puede consultarse, modificarse y distribuirse conforme a las condiciones de sus licencias. Esto ha favorecido el desarrollo de numerosas distribuciones adaptadas a diferentes necesidades, tanto personales como profesionales.

### Componentes de un sistema Linux

El siguiente esquema muestra de forma simplificada cómo se relacionan los principales componentes del sistema.

```mermaid
flowchart TD
    A["Usuario"] --> B["Aplicaciones y herramientas"]
    B --> C["Kernel de Linux"]
    C --> D["Hardware"]
```

!!! info "Linux y GNU/Linux"

    En muchas distribuciones, el núcleo Linux se combina con herramientas del proyecto GNU y otros componentes de software libre. Por ello, también puede encontrarse la denominación **GNU/Linux**, especialmente cuando se hace referencia al sistema completo.

## ¿Qué es Linux?

Linux se utiliza en numerosos entornos empresariales gracias a su flexibilidad, sus posibilidades de administración y su capacidad para adaptarse a diferentes necesidades. Puede emplearse tanto en equipos de trabajo como en servidores encargados de proporcionar servicios a otros dispositivos de la red.

Su utilización no implica necesariamente sustituir Windows en todos los equipos. En muchas organizaciones, ambos sistemas pueden convivir y desempeñar funciones diferentes según las necesidades de los usuarios y los servicios que se deban administrar.

### Principales ventajas

Entre las características que hacen de Linux una alternativa interesante para las empresas destacan:

- **Flexibilidad y personalización:** permite adaptar el sistema a las necesidades de cada organización, instalando los componentes y herramientas necesarios para desempeñar una función concreta.

- **Administración y automatización:** facilita la realización de tareas mediante comandos, scripts y herramientas de administración, lo que resulta especialmente útil para gestionar servidores, usuarios y servicios.

- **Estabilidad y disponibilidad:** determinadas distribuciones están orientadas a entornos donde es importante mantener los servicios funcionando de forma continua, siempre que el sistema esté correctamente configurado y mantenido.

- **Costes de licencias:** muchas distribuciones pueden utilizarse sin pagar licencias de uso. No obstante, la implantación, el mantenimiento, la formación y el soporte profesional pueden generar otros costes.

- **Seguridad y control de acceso:** dispone de mecanismos para administrar usuarios, grupos, permisos y servicios, así como herramientas para proteger las comunicaciones y supervisar el funcionamiento del sistema.

- **Variedad de aplicaciones:** puede utilizarse para alojar páginas web, compartir archivos, gestionar bases de datos, realizar copias de seguridad y proporcionar servicios de red, entre otras funciones.

### Ejemplos de utilización empresarial

| Necesidad de la empresa | Aplicación de Linux |
| :--- | :--- |
| Publicar una página web | Configurar un servidor web con Apache o Nginx. |
| Compartir documentos | Implementar un servidor de archivos mediante Samba. |
| Gestionar bases de datos | Instalar sistemas como MariaDB o PostgreSQL. |
| Administrar equipos remotamente | Utilizar SSH para acceder a otros sistemas de forma segura. |
| Centralizar usuarios | Implementar un servicio de directorio mediante OpenLDAP. |
| Realizar copias de seguridad | Programar tareas mediante scripts y herramientas especializadas. |
| Supervisar servidores | Utilizar herramientas de monitorización para consultar su estado y rendimiento. |

### Aspectos que deben tenerse en cuenta

Aunque Linux ofrece numerosas posibilidades, su implantación también puede presentar dificultades.

Algunas aplicaciones empresariales están desarrolladas específicamente para Windows y pueden requerir alternativas o soluciones de compatibilidad. Además, los empleados acostumbrados a otros sistemas operativos pueden necesitar formación para familiarizarse con el nuevo entorno.

También es necesario valorar la compatibilidad con los dispositivos de la empresa, la disponibilidad de soporte técnico y los conocimientos del personal encargado de administrar los equipos.

Por tanto, la elección de Linux debe responder a las necesidades reales de cada organización, considerando tanto sus ventajas como los recursos necesarios para utilizarlo y mantenerlo correctamente.

!!! example "Ejemplo de aplicación en una empresa"

    Una empresa cuyos empleados utilizan Windows para sus tareas habituales decide incorporar un servidor Linux para centralizar determinados servicios internos.

    El departamento de informática configura el servidor para almacenar archivos compartidos, realizar copias de seguridad y permitir su administración remota mediante SSH.

    De esta manera, los empleados pueden continuar utilizando sus equipos habituales mientras Linux proporciona algunos de los servicios necesarios para el funcionamiento de la organización.


## ¿Por qué utilizar Linux en una empresa?

Linux se utiliza en numerosos entornos empresariales gracias a su flexibilidad, sus posibilidades de administración y su capacidad para adaptarse a diferentes necesidades. Puede emplearse tanto en equipos de trabajo como en servidores encargados de proporcionar servicios a otros dispositivos de la red.

Su utilización no implica necesariamente sustituir Windows en todos los equipos. En muchas organizaciones, ambos sistemas pueden convivir y desempeñar funciones diferentes según las necesidades de los usuarios y los servicios que se deban administrar.

### Principales ventajas

Entre las características que hacen de Linux una alternativa interesante para las empresas destacan:

- **Flexibilidad y personalización:** permite adaptar el sistema a las necesidades de cada organización, instalando los componentes y herramientas necesarios para desempeñar una función concreta.

- **Administración y automatización:** facilita la realización de tareas mediante comandos, scripts y herramientas de administración, lo que resulta especialmente útil para gestionar servidores, usuarios y servicios.

- **Estabilidad y disponibilidad:** determinadas distribuciones están orientadas a entornos donde es importante mantener los servicios funcionando de forma continua, siempre que el sistema esté correctamente configurado y mantenido.

- **Costes de licencias:** muchas distribuciones pueden utilizarse sin pagar licencias de uso. No obstante, la implantación, el mantenimiento, la formación y el soporte profesional pueden generar otros costes.

- **Seguridad y control de acceso:** dispone de mecanismos para administrar usuarios, grupos, permisos y servicios, así como herramientas para proteger las comunicaciones y supervisar el funcionamiento del sistema.

- **Variedad de aplicaciones:** puede utilizarse para alojar páginas web, compartir archivos, gestionar bases de datos, realizar copias de seguridad y proporcionar servicios de red, entre otras funciones.

### Ejemplos de utilización empresarial

| Necesidad de la empresa | Aplicación de Linux |
| :--- | :--- |
| Publicar una página web | Configurar un servidor web con Apache o Nginx. |
| Compartir documentos | Implementar un servidor de archivos mediante Samba. |
| Gestionar bases de datos | Instalar sistemas como MariaDB o PostgreSQL. |
| Administrar equipos remotamente | Utilizar SSH para acceder a otros sistemas de forma segura. |
| Centralizar usuarios | Implementar un servicio de directorio mediante OpenLDAP. |
| Realizar copias de seguridad | Programar tareas mediante scripts y herramientas especializadas. |
| Supervisar servidores | Utilizar herramientas de monitorización para consultar su estado y rendimiento. |

### Aspectos que deben tenerse en cuenta

Aunque Linux ofrece numerosas posibilidades, su implantación también puede presentar dificultades.

Algunas aplicaciones empresariales están desarrolladas específicamente para Windows y pueden requerir alternativas o soluciones de compatibilidad. Además, los empleados acostumbrados a otros sistemas operativos pueden necesitar formación para familiarizarse con el nuevo entorno.

También es necesario valorar la compatibilidad con los dispositivos de la empresa, la disponibilidad de soporte técnico y los conocimientos del personal encargado de administrar los equipos.

Por tanto, la elección de Linux debe responder a las necesidades reales de cada organización, considerando tanto sus ventajas como los recursos necesarios para utilizarlo y mantenerlo correctamente.

!!! example "Ejemplo de aplicación en una empresa"

    Una empresa cuyos empleados utilizan Windows para sus tareas habituales decide incorporar un servidor Linux para centralizar determinados servicios internos.

    El departamento de informática configura el servidor para almacenar archivos compartidos, realizar copias de seguridad y permitir su administración remota mediante SSH.

    De esta manera, los empleados pueden continuar utilizando sus equipos habituales mientras Linux proporciona algunos de los servicios necesarios para el funcionamiento de la organización.


## Principales distribuciones

Una **distribución de Linux** es un sistema operativo que combina el núcleo Linux con un conjunto de herramientas, aplicaciones y componentes necesarios para su funcionamiento.

Existen numerosas distribuciones, cada una desarrollada con determinados objetivos. Algunas priorizan la facilidad de uso y la experiencia gráfica, mientras que otras están especialmente orientadas a servidores, administración empresarial o desarrollo de software.

Aunque comparten el núcleo Linux, pueden presentar diferencias en su interfaz, las aplicaciones incluidas, los sistemas de actualización y las herramientas utilizadas para instalar y administrar programas.

### Distribuciones más conocidas

| Distribución | Características principales | Aplicaciones habituales |
| :--- | :--- | :--- |
| **Ubuntu** | Basada en Debian. Ofrece versiones para escritorio y servidor, incluidas ediciones LTS con mantenimiento prolongado. | Equipos de trabajo, servidores y servicios en la nube. |
| **Debian** | Desarrollada por una comunidad. Su rama estable prioriza la fiabilidad y el mantenimiento del sistema. | Servidores, estaciones de trabajo e infraestructuras de red. |
| **Linux Mint** | Centrada en facilitar el uso del escritorio, con entornos gráficos como Cinnamon. | Ordenadores personales y equipos de usuarios que comienzan con Linux. |
| **Fedora** | Distribución comunitaria que incorpora tecnologías y versiones de software recientes. | Estaciones de trabajo, desarrollo de software y servidores. |
| **Red Hat Enterprise Linux (RHEL)** | Distribución empresarial con soporte comercial, mantenimiento y herramientas de administración corporativa. | Servidores e infraestructuras empresariales. |
| **Rocky Linux** | Distribución comunitaria orientada al entorno empresarial y diseñada para mantener compatibilidad con RHEL. | Servidores y servicios empresariales. |

### ¿Qué distribución utilizaremos en esta guía?

Para los ejemplos y procedimientos prácticos utilizaremos principalmente **Ubuntu y Debian**, debido a su amplia documentación y a sus posibilidades de uso tanto en equipos personales como en servidores.

Ambas distribuciones pertenecen a la misma familia y comparten numerosas herramientas de administración. Por ejemplo, utilizan el gestor de paquetes **APT** para instalar, actualizar y eliminar software.

Sin embargo, no todas las distribuciones emplean las mismas herramientas. Fedora, Red Hat Enterprise Linux y Rocky Linux pertenecen a otra familia y utilizan habitualmente **DNF** como gestor de paquetes.

Por ello, aunque muchos comandos básicos de Linux son comunes a diferentes distribuciones, determinados procedimientos de instalación y configuración pueden variar.

!!! tip "¿Es necesario aprender todas las distribuciones?"

    No es necesario conocerlas todas para empezar a utilizar Linux.

    Lo más importante es comprender los conceptos fundamentales del sistema y aprender a trabajar con una distribución concreta. Muchos de esos conocimientos podrán aplicarse posteriormente a otras distribuciones, teniendo en cuenta sus particularidades.


## Diferencias entre Windows y Linux

Windows y Linux son sistemas operativos que permiten utilizar aplicaciones, gestionar archivos, administrar usuarios y controlar los recursos de un equipo. Aunque comparten muchas funciones, presentan diferencias en su organización, sus herramientas de administración y su forma de gestionar determinados componentes.

Windows es un sistema operativo desarrollado por Microsoft, ampliamente utilizado en equipos personales y entornos empresariales. Por su parte, las distribuciones de Linux combinan el núcleo Linux con diferentes herramientas y aplicaciones, ofreciendo alternativas para equipos de escritorio, servidores y otras infraestructuras.

Para un empleado acostumbrado a Windows, el cambio más importante no consiste únicamente en aprender nuevos comandos, sino también en comprender cómo se organiza y administra el sistema.

### Principales diferencias

| Característica | Windows | Linux |
| :--- | :--- | :--- |
| **Licencias** | Sistema propietario, generalmente sujeto a licencias comerciales. | El núcleo es de código abierto y muchas distribuciones pueden utilizarse gratuitamente, aunque existen soluciones comerciales. |
| **Interfaz de usuario** | Dispone de un entorno gráfico integrado y herramientas de administración. | Puede utilizar distintos entornos gráficos o funcionar sin ellos, especialmente en servidores. |
| **Sistema de archivos** | Organiza habitualmente las unidades mediante letras, como `C:\` o `D:\`. | Utiliza una estructura de directorios que comienza en la raíz `/`, donde se integran los sistemas de archivos montados. |
| **Terminal** | Permite utilizar herramientas como CMD y PowerShell. | Utiliza diferentes shells, como Bash, para ejecutar comandos y scripts. |
| **Instalación de software** | Permite instalar aplicaciones mediante instaladores, Microsoft Store o gestores como WinGet. | Utiliza habitualmente repositorios y gestores de paquetes, como APT o DNF, además de otros métodos. |
| **Usuarios y permisos** | Gestiona cuentas y permisos mediante herramientas gráficas, comandos y mecanismos como las ACL. | Gestiona usuarios, grupos y permisos mediante herramientas gráficas, comandos y mecanismos como los permisos tradicionales y las ACL. |
| **Configuración del sistema** | Combina herramientas gráficas, archivos de configuración y el Registro de Windows. | Muchas configuraciones se almacenan en archivos de texto, frecuentemente dentro de `/etc`. |
| **Administración de servicios** | Dispone del Administrador de servicios y herramientas como PowerShell. | Muchas distribuciones utilizan `systemd` y herramientas como `systemctl`. |

### Ejemplo práctico: consultar archivos y directorios

Una misma operación puede realizarse mediante comandos diferentes dependiendo del sistema operativo.

Por ejemplo, para consultar el contenido del directorio actual podemos utilizar:

=== "Windows (CMD)"

    ```cmd
    dir
    ```

    Muestra los archivos y carpetas que contiene el directorio actual.

=== "Linux (Bash)"

    ```bash
    ls -la
    ```

    Muestra los archivos y directorios, incluidos los ocultos, junto con información adicional como los permisos y propietarios.

Aunque la sintaxis sea diferente, ambos comandos permiten consultar el contenido de un directorio.

### Adaptación a un entorno Linux

La transición de Windows a Linux no requiere abandonar todas las herramientas conocidas. Muchas tareas cotidianas, como abrir documentos, navegar por Internet o gestionar carpetas, pueden realizarse mediante interfaces gráficas similares a las utilizadas en Windows.

Sin embargo, aprender a utilizar la terminal permite acceder a otras posibilidades de administración, especialmente útiles en servidores y entornos empresariales donde determinadas tareas se realizan de forma remota o automatizada.

!!! info "¿Es necesario utilizar siempre la terminal?"

    No. Linux puede utilizarse mediante una interfaz gráfica, dependiendo de la distribución y de cómo se haya instalado.

    No obstante, conocer los comandos básicos facilita la administración, la resolución de problemas y la automatización de tareas, por lo que constituye una habilidad importante para quienes trabajan con sistemas Linux.


## Interfaz gráfica y terminal

Linux permite interactuar con el sistema de diferentes maneras, dependiendo de las necesidades del usuario y de la configuración del equipo. Las dos formas más habituales son la **interfaz gráfica de usuario (GUI)** y la **interfaz de línea de comandos (CLI)**.

Ambas permiten realizar tareas como gestionar archivos, ejecutar aplicaciones o configurar el sistema, aunque utilizan métodos de interacción diferentes.

### Interfaz gráfica (GUI)

La **interfaz gráfica de usuario** (*Graphical User Interface*) permite interactuar con el sistema mediante elementos visuales, como ventanas, iconos, menús y botones.

Su funcionamiento resulta familiar para los usuarios de Windows, ya que muchas operaciones pueden realizarse utilizando el ratón y el teclado, sin necesidad de escribir comandos.

En Linux existen diferentes entornos de escritorio, entre los que destacan GNOME, KDE Plasma y Cinnamon. Estos proporcionan herramientas gráficas para gestionar archivos, ejecutar programas y configurar diferentes aspectos del sistema.

### Interfaz de línea de comandos (CLI)

La **interfaz de línea de comandos** (*Command-Line Interface*) permite interactuar con el sistema introduciendo instrucciones de texto.

En lugar de utilizar ventanas y menús para realizar una operación, el usuario escribe un comando que el sistema interpreta y ejecuta.

Esta forma de trabajo es especialmente útil en la administración de sistemas, ya que facilita la ejecución de tareas repetitivas, la automatización de procedimientos y la gestión remota de servidores.

### ¿Qué diferencia hay entre terminal y shell?

Aunque ambos términos suelen utilizarse indistintamente, representan componentes diferentes:

- **Terminal:** es la interfaz o aplicación que permite introducir comandos y visualizar sus resultados. En un entorno gráfico se utiliza habitualmente un emulador de terminal.

- **Shell:** es el programa que interpreta las instrucciones introducidas por el usuario y permite ejecutar comandos y otras operaciones. Una de las shells más utilizadas en Linux es **Bash**, aunque existen otras, como Zsh.

Por ejemplo, cuando abrimos una aplicación de terminal y escribimos un comando, la shell lo interpreta y solicita su ejecución.

| Concepto | Función |
| :--- | :--- |
| **GUI** | Permite interactuar mediante elementos gráficos. |
| **CLI** | Permite introducir instrucciones mediante texto. |
| **Terminal** | Proporciona un entorno desde el que introducir comandos y consultar resultados. |
| **Shell** | Interpreta comandos y permite ejecutar programas y scripts. |
| **Bash** | Es una shell ampliamente utilizada en sistemas Linux. |

### Ejemplo práctico: crear un directorio

Una misma operación puede realizarse desde la interfaz gráfica o mediante la terminal.

Imaginemos que un empleado necesita crear una carpeta llamada `proyecto-linux` dentro de su directorio personal.

=== "Interfaz gráfica"

    1. Abrir el gestor de archivos.
    2. Acceder a la carpeta personal del usuario.
    3. Hacer clic derecho en un espacio vacío.
    4. Seleccionar la opción para crear una carpeta.
    5. Introducir el nombre `proyecto-linux` y confirmar.

=== "Terminal Linux"

    Podemos realizar la misma operación ejecutando:

    ```bash
    mkdir ~/proyecto-linux
    ```

    El comando `mkdir` crea un directorio y el símbolo `~` representa el directorio personal del usuario actual en este contexto.

    Para comprobar que existe, podemos ejecutar:

    ```bash
    ls -ld ~/proyecto-linux
    ```

    Este último comando muestra información sobre el directorio creado, incluidos sus permisos y propietario.

Ambos métodos permiten obtener el mismo resultado, aunque mediante procedimientos diferentes.

### ¿Qué método es más adecuado?

La elección depende de la tarea que se necesite realizar y de los conocimientos del usuario.

La interfaz gráfica resulta especialmente cómoda para operaciones cotidianas, mientras que la terminal ofrece ventajas para administrar servidores, automatizar tareas y ejecutar procedimientos repetitivos.

Además, algunos servidores Linux se instalan sin entorno gráfico para reducir el consumo de recursos y los componentes que necesitan mantenimiento. En estos casos, la administración se realiza habitualmente mediante comandos, tanto localmente como a través de conexiones remotas.

!!! tip "¿Por dónde empezar?"

    Si estás acostumbrado a Windows, puedes comenzar utilizando un entorno gráfico de Linux para familiarizarte con sus aplicaciones y la organización de archivos.

    A medida que avances, aprender los comandos básicos te permitirá realizar las mismas tareas desde la terminal y conocer otras posibilidades de administración.

    No es necesario abandonar la interfaz gráfica: ambas formas de interacción pueden complementarse.

## Organización del sistema de archivos

## Organización del sistema de archivos

Linux organiza los archivos y directorios mediante una **estructura jerárquica en forma de árbol**, en la que todos los elementos parten de un único directorio principal, denominado **directorio raíz**, representado mediante el símbolo `/`.

A diferencia de Windows, donde habitualmente encontramos unidades identificadas mediante letras como `C:\` o `D:\`, Linux integra los distintos sistemas de archivos dentro de una misma estructura de directorios.

Por ejemplo, los documentos personales de un empleado podrían encontrarse en la siguiente ubicación:

`/home/empleado/Documentos/informe.txt`

Esta ruta indica que el archivo `informe.txt` se encuentra dentro de la carpeta `Documentos`, situada en el directorio personal del usuario `empleado`.

### Estructura principal de directorios

En Linux, los directorios tienen funciones específicas. Su organización sigue habitualmente las recomendaciones del estándar **FHS (Filesystem Hierarchy Standard)**, que establece criterios para distribuir los archivos del sistema.


### Ejemplo de jerarquía de directorios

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

### Rutas absolutas y relativas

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

### Primer contacto con la estructura de Linux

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
