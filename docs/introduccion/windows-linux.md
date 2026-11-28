# Windows y Linux: diferencias e interacción

## Diferencias entre Windows y Linux

Windows y Linux son sistemas operativos que permiten utilizar aplicaciones, gestionar archivos, administrar usuarios y controlar los recursos de un equipo. Aunque comparten muchas funciones, presentan diferencias en su organización, sus herramientas de administración y su forma de gestionar determinados componentes.

Windows es un sistema operativo desarrollado por Microsoft, ampliamente utilizado en equipos personales y entornos empresariales. Por su parte, las distribuciones de Linux combinan el núcleo Linux con diferentes herramientas y aplicaciones, ofreciendo alternativas para equipos de escritorio, servidores y otras infraestructuras.

Para un empleado acostumbrado a Windows, el cambio más importante no consiste únicamente en aprender nuevos comandos, sino también en comprender cómo se organiza y administra el sistema.

Una de las diferencias más visibles se encuentra en la organización de archivos y directorios, que se explica con mayor detalle en [Organización del sistema de archivos](sistema-archivos.md).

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

### Herramientas para el trabajo diario

La adaptación a Linux no significa necesariamente renunciar a las aplicaciones habituales de una empresa. Existen programas disponibles para ambos sistemas operativos y otras alternativas que permiten realizar tareas similares.

La siguiente tabla muestra algunos ejemplos de herramientas que pueden utilizarse en diferentes ámbitos profesionales.

| Área de trabajo | Herramientas habituales en Windows | Opciones disponibles en Linux |
| :--- | :--- | :--- |
| **Ofimática** | Microsoft Office | LibreOffice, ONLYOFFICE |
| **Navegación web** | Microsoft Edge, Google Chrome | Firefox, Chromium, Google Chrome |
| **Correo electrónico** | Microsoft Outlook | Thunderbird, clientes de correo web |
| **Comunicación** | Microsoft Teams, Zoom | Microsoft Teams (versión web), Zoom |
| **Diseño y edición** | Adobe Photoshop, Illustrator | GIMP, Inkscape |
| **Desarrollo de software** | Visual Studio Code, Git | Visual Studio Code, Git |
| **Virtualización** | Hyper-V, VirtualBox | KVM/QEMU, VirtualBox |
| **Administración remota** | Escritorio remoto, PuTTY, OpenSSH | OpenSSH, Remmina |
| **Análisis de redes** | Wireshark | Wireshark, tcpdump |
| **Copias de seguridad** | Historial de archivos y otras herramientas | Déjà Dup, rsync, BorgBackup |

Es importante tener en cuenta que estas aplicaciones no siempre ofrecen exactamente las mismas funciones ni son totalmente compatibles entre sí. Antes de sustituir un programa, la empresa debe comprobar que la alternativa elegida permite realizar las tareas necesarias y trabajar con sus formatos de archivo.

Algunas herramientas, como Visual Studio Code, Git o Wireshark, están disponibles tanto en Windows como en Linux. En estos casos, el empleado puede continuar utilizando programas que ya conoce.

!!! tip "Adaptación progresiva al entorno de trabajo"

    Antes de cambiar el sistema operativo de un puesto de trabajo, es recomendable identificar las aplicaciones que utiliza el empleado y comprobar su disponibilidad o sus posibles alternativas en Linux.

    De esta manera, la transición puede planificarse sin interrumpir innecesariamente las tareas habituales de la empresa.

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

Para ampliar la información sobre su funcionamiento y sus posibilidades, puede consultarse el [manual oficial de GNU Bash](https://www.gnu.org/software/bash/manual/).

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