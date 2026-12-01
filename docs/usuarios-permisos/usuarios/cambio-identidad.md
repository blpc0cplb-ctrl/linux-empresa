# Cambio de identidad y entorno de usuario

En Linux es posible trabajar temporalmente con la identidad de otro usuario sin necesidad de cerrar la sesión gráfica actual.

Esta posibilidad resulta especialmente útil para los administradores de sistemas, ya que permite comprobar el funcionamiento de las cuentas, reproducir incidencias y verificar el acceso a los recursos desde la perspectiva de diferentes empleados.

## Cambio de usuario mediante su

El comando `su` (Substitute User) permite ejecutar una shell con la identidad de otro usuario.

En nuestro laboratorio accederemos a la cuenta de Ana desde la cuenta habitual `migration`.

```bash
su - ana
```

![Cambio de identidad al usuario Ana](../../imagenes/usuarios_permisos/usuarios/cambioUsuAna.png)

El sistema solicita la contraseña de Ana y, tras autenticar correctamente a la usuaria, modifica el prompt de la terminal.

Observamos que cambia el nombre de usuario, pero se mantiene el nombre del equipo (`mkdocs`), puesto que seguimos trabajando en el mismo sistema.

### Diferencia entre su y su -

| Característica | `su ana` | `su - ana` |
| :--- | :--- | :--- |
| Cambia la identidad del usuario | Sí | Sí |
| Inicia una shell de login | No | Sí |
| Accede al directorio personal del usuario | No | Sí |
| Prepara un entorno similar al de un inicio de sesión | No completamente | Sí |

En nuestras prácticas utilizaremos `su -` para reproducir el entorno de trabajo del empleado de forma más completa.

## Comprobación de la identidad y del entorno

Una vez realizado el cambio, podemos verificar nuestra identidad y las características del nuevo entorno mediante los siguientes comandos:

```bash
whoami
id
pwd
echo $HOME
```

![Comprobación de la identidad y entorno de Ana](../../imagenes/usuarios_permisos/usuarios/comprobacionIdentAna.png)

Los resultados obtenidos confirman que estamos trabajando con la cuenta de Ana.

| Comando | Resultado | Interpretación |
| :--- | :--- | :--- |
| `whoami` | `ana` | Identidad efectiva del usuario. |
| `id` | UID 1001 y GID 1001 | Identificadores y pertenencia a grupos. |
| `pwd` | `/home/ana` | Directorio de trabajo actual. |
| `echo $HOME` | `/home/ana` | Directorio personal asociado al entorno del usuario. |

!!! note "Directorio actual y directorio personal"

    Aunque `pwd` y `echo $HOME` devuelven el mismo resultado en este ejemplo, representan conceptos diferentes.

    Si Ana se desplaza a otro directorio, el resultado de `pwd` cambiará, mientras que la variable `$HOME` seguirá identificando su directorio personal.

## Consulta de las sesiones registradas

Podemos comprobar las sesiones registradas mediante:

```bash
who
```

![Consulta de sesiones tras el cambio de identidad](../../imagenes/usuarios_permisos/usuarios/whoAna.png)

En nuestro laboratorio aparecen tanto las entradas anteriores de `migration` como una nueva entrada correspondiente a Ana, asociada al pseudoterminal `pts/0`.

Esto demuestra que el cambio de identidad no ha sustituido ni cerrado la sesión original.

La forma en que se registran las sesiones abiertas mediante `su` puede variar según la configuración del sistema.

## El entorno personal del usuario

Cada usuario dispone de su propio directorio personal, donde puede almacenar documentos, preferencias y archivos de configuración.

Para consultar su contenido, incluidos los archivos ocultos, utilizamos:

```bash
ls -la
```

![Contenido inicial del directorio personal de Ana](../../imagenes/usuarios_permisos/usuarios/contenidoDirectAna.png)

Entre los elementos encontrados podemos destacar:

| Elemento | Función |
| :--- | :--- |
| `.bashrc` | Configuración de Bash para shells interactivas que no son de login. |
| `.bash_logout` | Comandos que pueden ejecutarse al finalizar una shell de login de Bash. |
| `.profile` | Configuración del entorno de inicio de sesión. |
| `.local` | Directorio destinado a determinados datos y archivos propios del usuario. |
| `.face` | Imagen asociada al perfil del usuario. |
| `.face.icon` | Enlace simbólico a la imagen del perfil. |

Parte de estos elementos procede de la plantilla `/etc/skel`, mientras que otros pueden generarse durante el inicio de sesión.

## Creación de archivos con la nueva identidad

Para comprobar cómo influye la identidad del usuario en la propiedad de los recursos, crearemos un documento de prueba desde la cuenta de Ana.

```bash
touch documento_ana.txt
ls -l documento_ana.txt
```

![Comprobación de la propiedad del documento creado](../../imagenes/usuarios_permisos/usuarios/comprobacionPropiedadDocumento.png)

El resultado muestra que tanto el usuario propietario como el grupo propietario del archivo son `ana`.

```mermaid
flowchart TD
    A["Usuario ana - UID 1001"] -->|Crea| B["documento_ana.txt"]
    B --> C["Propietario: ana"]
    B --> D["Grupo propietario: ana"]
```

En este ejemplo, Linux ha asignado automáticamente la propiedad del documento de acuerdo con la identidad utilizada durante su creación y las características del directorio.

!!! info "Propiedad y permisos"

    La propiedad de los archivos está directamente relacionada con el control de acceso a los recursos.

    En los siguientes apartados estudiaremos cómo consultar y modificar estas propiedades, así como los permisos asociados.

## Regreso a la identidad original

Para finalizar la shell iniciada mediante `su` y regresar a nuestra cuenta habitual, ejecutamos:

```bash
exit
whoami
```

![Regreso y comprobación de la identidad original](../../imagenes/usuarios_permisos/usuarios/regresoMigration.png)

El resultado confirma que volvemos a trabajar como `migration`.

```mermaid
flowchart TD
    A["Shell original: migration"] -->|su - ana| B["Nueva shell: ana"]
    B --> C["Trabajo con la identidad de Ana"]
    C -->|exit| D["Regreso a migration"]
```

La shell original permanece disponible durante el procedimiento, por lo que no es necesario cerrar la terminal ni reiniciar el equipo.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `su usuario` | Cambiar de identidad. |
| `su - usuario` | Cambiar de identidad iniciando una shell de login. |
| `whoami` | Consultar la identidad efectiva. |
| `id` | Consultar los identificadores y grupos del usuario. |
| `echo $HOME` | Mostrar el directorio personal definido en el entorno. |
| `who` | Consultar las sesiones registradas. |
| `exit` | Finalizar la shell actual. |

[Continuar con la modificación y gestión de cuentas](gestion-cuentas.md)