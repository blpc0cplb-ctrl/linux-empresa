# Gestión de grupos

En un entorno empresarial, diferentes empleados pueden necesitar acceder a los mismos documentos, aplicaciones y recursos.

Linux permite organizar las cuentas mediante grupos, facilitando la administración de permisos y evitando tener que configurar individualmente el acceso de cada usuario.

## Grupo principal y grupos secundarios

Cada usuario dispone de un grupo principal, identificado mediante un GID, y puede pertenecer adicionalmente a uno o varios grupos secundarios.

| Tipo de grupo | Características |
| :--- | :--- |
| Grupo principal | Grupo asociado inicialmente a la cuenta del usuario. Habitualmente se utiliza al crear archivos, salvo que existan otras configuraciones. |
| Grupos secundarios | Grupos adicionales que permiten compartir recursos y asignar determinados permisos. |

En nuestro laboratorio utilizaremos tres cuentas para representar a los empleados de diferentes departamentos de Migration.

```bash
id ana
id alberto
id blanca
```

![Identificación inicial de los empleados](../imagenes/usuarios_permisos/grupos/comprobacionCuentas.png)

Inicialmente, cada empleado pertenece a su grupo privado y al grupo secundario `users`.

## Creación de grupos departamentales

El comando `groupadd` permite crear nuevos grupos en el sistema.

Crearemos un grupo para cada departamento de nuestra empresa.

```bash
sudo groupadd administracion
sudo groupadd soporte
sudo groupadd rrhh
```

![Creación de los grupos departamentales](../imagenes/usuarios_permisos/grupos/creacionGruposDepartamentos.png)

Para verificar su creación, consultaremos sus registros mediante `getent`.

```bash
getent group administracion
getent group soporte
getent group rrhh
```

![Comprobación de los grupos creados](../imagenes/usuarios_permisos/grupos/comprobacionGruposDepartamentos.png)

El sistema ha asignado un identificador numérico diferente a cada grupo.

| Departamento | Grupo | GID |
| :--- | :--- | :--- |
| Administración | `administracion` | 1005 |
| Soporte técnico | `soporte` | 1006 |
| Recursos Humanos | `rrhh` | 1007 |

Por el momento, los registros no contienen miembros explícitos.

## Incorporación de usuarios a los grupos

Para organizar a los empleados según sus funciones, utilizaremos el comando `usermod` acompañado de las opciones `-aG`.

```bash
sudo usermod -aG administracion blanca
sudo usermod -aG soporte alberto
sudo usermod -aG rrhh ana
```

![Incorporación de los empleados a sus departamentos](../imagenes/usuarios_permisos/grupos/incorporacionEmpleadosDepartamentos.png)

| Opción | Función |
| :--- | :--- |
| `-a` | Añade nuevas pertenencias conservando las anteriores. |
| `-G` | Especifica los grupos secundarios del usuario. |

!!! warning "Precaución al modificar grupos"

    Utilizar la opción `-G` sin `-a` puede sustituir la lista de grupos secundarios del usuario, eliminando pertenencias que podrían ser necesarias para su trabajo.

### Comprobación de la pertenencia

Podemos verificar los cambios consultando la identidad de cada empleado.

```bash
id ana
id alberto
id blanca
```

![Comprobación de los grupos de cada empleado](../imagenes/usuarios_permisos/grupos/comprobacionIncorporacion.png)

También podemos consultar directamente los miembros explícitos de cada grupo.

```bash
getent group administracion
getent group soporte
getent group rrhh
```

![Consulta de los miembros de los grupos departamentales](../imagenes/usuarios_permisos/grupos/consultaRegistrosGrupos.png)

La organización resultante de nuestra empresa es la siguiente:

```mermaid
flowchart TD
    A["Migration"] --> B["Administración"]
    A --> C["Soporte técnico"]
    A --> D["Recursos Humanos"]
    B --> E["Grupo administracion - GID 1005"]
    C --> F["Grupo soporte - GID 1006"]
    D --> G["Grupo rrhh - GID 1007"]
    E --> H["blanca"]
    F --> I["alberto"]
    G --> J["ana"]
```

Esta distribución nos permitirá configurar posteriormente el acceso a los documentos de cada departamento.

## Pertenencia a varios grupos

Un empleado puede necesitar colaborar con otros departamentos sin dejar de pertenecer a su grupo habitual.

En nuestro laboratorio simularemos que Alberto, perteneciente al departamento de Soporte técnico, necesita colaborar temporalmente con Administración.

```bash
sudo usermod -aG administracion alberto
id alberto
getent group administracion
```

![Incorporación de Alberto a un segundo grupo departamental](../imagenes/usuarios_permisos/grupos/pertenenciaVariosDepartamentos.png)

Los resultados muestran que Alberto pertenece simultáneamente a los grupos `soporte` y `administracion`, además de conservar sus pertenencias anteriores.

```mermaid
flowchart TD
    A["administracion"] --- B["blanca"]
    A --- C["alberto"]
    D["soporte"] --- C
```

Esto permite gestionar el acceso a los recursos de diferentes departamentos sin necesidad de crear cuentas adicionales para un mismo empleado.

## Retirada de usuarios de un grupo

Una vez finalizada la colaboración, podemos retirar a Alberto del grupo `administracion`.

Para ello utilizaremos el comando `gpasswd` con la opción `-d`.

```bash
sudo gpasswd -d alberto administracion
id alberto
getent group administracion
```

![Retirada de Alberto del grupo Administración](../imagenes/usuarios_permisos/grupos/retiradaEmpleadoGrupo.png)

Las comprobaciones confirman que Alberto ya no pertenece al grupo `administracion`, pero conserva su cuenta, su grupo principal y su pertenencia al departamento de Soporte técnico.

!!! info "Aplicación de los cambios"

    Las modificaciones de los grupos secundarios se aplican normalmente al iniciar una nueva sesión.

    Una sesión que ya estuviera abierta podría conservar temporalmente los grupos asignados al iniciarse.

## Otras operaciones de administración

Además de crear grupos y gestionar sus miembros, Linux dispone de herramientas para modificar o eliminar grupos existentes.

| Comando | Finalidad |
| :--- | :--- |
| `sudo groupmod -n nuevo antiguo` | Cambiar el nombre de un grupo. |
| `sudo groupdel grupo` | Eliminar un grupo existente, siempre que no sea el grupo principal de una cuenta. |
| `groups usuario` | Consultar los nombres de los grupos de un usuario. |

Antes de eliminar un grupo, es importante revisar los recursos que tiene asociados, puesto que podrían conservar su GID aunque el grupo deje de existir.

## Aplicación en el entorno empresarial

La organización mediante grupos facilita la asignación de permisos en función de las responsabilidades de cada empleado.

En lugar de configurar individualmente el acceso a cada documento, podemos asociar los recursos a grupos departamentales y administrar la pertenencia de los usuarios según sus funciones.

!!! tip "Principio de mínimo privilegio"

    Cada empleado debe pertenecer únicamente a los grupos necesarios para realizar su trabajo.

    Las pertenencias temporales deben revisarse y retirarse cuando dejan de ser necesarias.

## Resumen de comandos

| Comando | Finalidad |
| :--- | :--- |
| `sudo groupadd grupo` | Crear un grupo. |
| `getent group grupo` | Consultar el registro de un grupo. |
| `sudo usermod -aG grupo usuario` | Añadir un usuario a un grupo secundario. |
| `sudo gpasswd -d usuario grupo` | Retirar un usuario de un grupo. |
| `id usuario` | Consultar los identificadores y grupos del usuario. |
| `groups usuario` | Consultar los nombres de sus grupos. |
| `sudo groupmod` | Modificar un grupo. |
| `sudo groupdel grupo` | Eliminar un grupo. |