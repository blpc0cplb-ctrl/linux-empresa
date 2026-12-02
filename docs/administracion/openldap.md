# Autenticación centralizada con OpenLDAP

Cuando una empresa dispone de numerosos equipos y empleados, gestionar las cuentas de usuario de forma independiente en cada ordenador puede resultar complicado.

Por ejemplo, la incorporación de un empleado podría requerir la creación de su cuenta en varios equipos. Del mismo modo, su baja obligaría a revisar todos los sistemas en los que dispone de acceso.

Para facilitar estas tareas, existen servicios de directorio que permiten centralizar la información relativa a las identidades de los usuarios.

## ¿Qué es OpenLDAP?

LDAP (Lightweight Directory Access Protocol) es un protocolo que permite acceder y gestionar información almacenada en un servicio de directorio a través de la red.

OpenLDAP es una implementación libre de este protocolo que permite almacenar y consultar información estructurada sobre usuarios, grupos y otros elementos de una organización.

En un entorno empresarial Linux, puede utilizarse como parte de una solución de autenticación centralizada.

### Administración local frente a administración centralizada

En los apartados anteriores hemos trabajado con cuentas locales, cuya información se almacena en cada equipo.

Mediante un directorio centralizado podemos proporcionar información de identidad a diferentes equipos desde un servicio común.

=== "Administración local"

    ```mermaid
    flowchart TD
        A["Equipo 1"] --> B["Usuarios locales"]
        C["Equipo 2"] --> D["Usuarios locales"]
        E["Equipo 3"] --> F["Usuarios locales"]
    ```

    Cada equipo mantiene sus propias cuentas de usuario.

=== "Administración centralizada"

    ```mermaid
    flowchart TD
        A["Servidor OpenLDAP"] --- B["Equipo 1"]
        A --- C["Equipo 2"]
        A --- D["Equipo 3"]
    ```

    Los equipos cliente pueden consultar las identidades almacenadas en un directorio común.

| Administración local | Administración centralizada |
| :--- | :--- |
| Cuentas gestionadas individualmente en cada equipo. | Identidades administradas desde un directorio común. |
| Mayor posibilidad de duplicidades. | Mayor coherencia de los datos de identidad. |
| Cambios realizados equipo por equipo. | Gestión centralizada de las entradas. |
| Adecuada para equipos independientes. | Especialmente útil en organizaciones con numerosos equipos. |

!!! info "Relación con Active Directory"

    En entornos Windows, Active Directory proporciona servicios de directorio y otras funcionalidades de administración centralizada.

    OpenLDAP permite implementar servicios de directorio mediante LDAP, pero no constituye por sí solo un sustituto completo de Active Directory, que también integra tecnologías como Kerberos y las políticas de grupo.

## Organización del directorio LDAP

La información de un directorio LDAP se organiza mediante una estructura jerárquica denominada DIT (Directory Information Tree).

Cada entrada dispone de atributos que describen sus características y de un nombre distinguido que permite identificarla dentro del directorio.

Para nuestra empresa utilizaremos el dominio de laboratorio `migration.test`.

```mermaid
flowchart TD
    A["dc=migration,dc=test"]
    A --> B["ou=usuarios"]
    A --> C["ou=grupos"]
    B --> D["uid=blanca.ldap"]
    B --> E["uid=alberto.ldap"]
    B --> F["uid=ana.ldap"]
    C --> G["cn=administracion"]
    C --> H["cn=soporte"]
    C --> I["cn=rrhh"]
```

Esta estructura representa una posible organización del directorio de Migration.

### Elementos principales

| Elemento | Significado | Ejemplo |
| :--- | :--- | :--- |
| DIT | Árbol de información del directorio. | Estructura completa de Migration. |
| DN | Distinguished Name: identifica de forma única una entrada dentro del directorio. | `uid=blanca.ldap,ou=usuarios,dc=migration,dc=test` |
| DC | Domain Component: componente del nombre de dominio. | `dc=migration` |
| OU | Organizational Unit: unidad organizativa. | `ou=usuarios` |
| CN | Common Name: nombre común de una entrada. | `cn=administracion` |
| UID | Atributo utilizado como identificador de usuario. | `uid=blanca.ldap` |

!!! note "UID en Linux y en LDAP"

    En Linux, el UID es el identificador numérico del usuario.

    En una entrada LDAP, el atributo `uid` puede contener su nombre de acceso, mientras que `uidNumber` almacena el identificador numérico utilizado por los sistemas Linux.

### Clases de objeto y atributos

Las clases de objeto (objectClass) determinan los atributos obligatorios y opcionales que puede contener una entrada.

| Clase de objeto | Finalidad |
| :--- | :--- |
| `organizationalUnit` | Representar unidades organizativas. |
| `inetOrgPerson` | Almacenar información descriptiva sobre personas. |
| `posixAccount` | Representar cuentas compatibles con sistemas POSIX. |
| `posixGroup` | Representar grupos compatibles con sistemas POSIX. |
| `shadowAccount` | Incorporar atributos relacionados con información de caducidad de cuentas y contraseñas. |

Para integrar cuentas LDAP en equipos Linux, resultan especialmente importantes los atributos `uidNumber`, `gidNumber`, `homeDirectory` y `loginShell`.

## Escenario empresarial de referencia

El siguiente procedimiento describe un posible despliegue de OpenLDAP en un entorno Debian GNU/Linux.

| Elemento | Configuración propuesta |
| :--- | :--- |
| Empresa | Migration |
| Servidor de directorio | `ldap.migration.test` |
| Dirección IP del servidor | `192.168.10.2` |
| Red interna de laboratorio | `192.168.10.0/24` |
| Dominio | `migration.test` |
| DN base | `dc=migration,dc=test` |
| Administrador del directorio | `cn=admin,dc=migration,dc=test` |
| Sistema cliente | Debian GNU/Linux |

```mermaid
flowchart TD
    A["Servidor Debian - OpenLDAP"]
    B["Red interna 192.168.10.0/24"]
    A --- B
    B --- C["Cliente Linux - Administración"]
    B --- D["Cliente Linux - Soporte"]
    B --- E["Cliente Linux - Recursos Humanos"]
```

!!! info "Escenario de referencia"

    La configuración presentada constituye una propuesta de despliegue empresarial.

    Las direcciones IP, nombres de equipo y parámetros deberán adaptarse al entorno donde se realice la instalación. Estos valores no representan necesariamente la configuración actual de nuestra máquina virtual.

## Instalación y configuración del servidor

En Debian podemos instalar el servidor OpenLDAP y sus herramientas de administración mediante los paquetes `slapd` y `ldap-utils`.

```bash
sudo apt update
sudo apt install slapd ldap-utils
```

| Paquete | Función |
| :--- | :--- |
| `slapd` | Servicio encargado de atender las peticiones LDAP. |
| `ldap-utils` | Herramientas de consulta y administración del directorio. |

Para configurar los parámetros iniciales del servidor podemos utilizar:

```bash
sudo dpkg-reconfigure slapd
```

Durante el asistente de configuración se establecerán, entre otros parámetros:

- Nombre de dominio DNS: `migration.test`.
- Nombre de la organización: `Migration`.
- Contraseña del administrador del directorio.

!!! warning "Reconfiguración del servicio"

    Este procedimiento está pensado para una instalación nueva de laboratorio.

    Reconfigurar un servidor LDAP que ya contiene información puede afectar a sus datos y a su configuración. Antes de hacerlo deben realizarse las copias de seguridad correspondientes.

Podemos consultar el estado del servicio mediante:

```bash
systemctl status slapd
```

Y comprobar la información publicada en la raíz del directorio:

```bash
ldapsearch -x -H ldap://localhost -s base -b "" namingContexts
```

El atributo `namingContexts` permite identificar las bases de datos del directorio anunciadas por el servidor.

## Creación de la estructura del directorio

LDAP permite importar información mediante archivos LDIF (LDAP Data Interchange Format).

Este formato representa las entradas del directorio mediante atributos y valores.

### Creación de unidades organizativas

Crearemos un archivo denominado `base.ldif` con el siguiente contenido:

```ldif
dn: ou=usuarios,dc=migration,dc=test
objectClass: organizationalUnit
ou: usuarios

dn: ou=grupos,dc=migration,dc=test
objectClass: organizationalUnit
ou: grupos
```

Las entradas se incorporan al directorio mediante `ldapadd`.

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f base.ldif
```

| Opción | Función |
| :--- | :--- |
| `-x` | Utiliza autenticación simple. |
| `-H` | Especifica la URI del servidor LDAP. |
| `-D` | Indica el DN utilizado para autenticarse. |
| `-W` | Solicita la contraseña de forma interactiva. |
| `-f` | Especifica el archivo LDIF que se va a importar. |

En este ejemplo utilizamos `localhost` porque la operación se realiza directamente en el servidor.

Para comprobar las entradas creadas podemos ejecutar:

```bash
ldapsearch -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" -W \
  -b "dc=migration,dc=test" "(objectClass=*)" dn
```

## Creación de usuarios y grupos corporativos

Para mantener la coherencia con los departamentos definidos anteriormente en Migration, utilizaremos los grupos Administración, Soporte técnico y Recursos Humanos.

### Identificadores propuestos

| Grupo LDAP | GID |
| :--- | :--- |
| `administracion` | 5001 |
| `soporte` | 5002 |
| `rrhh` | 5003 |

| Usuario LDAP | UID numérico | GID principal |
| :--- | :--- | :--- |
| `blanca.ldap` | 10001 | 5001 |
| `alberto.ldap` | 10002 | 5002 |
| `ana.ldap` | 10003 | 5003 |

!!! warning "Coherencia de identificadores"

    Los UID y GID asignados en el directorio deben planificarse para evitar coincidencias con las cuentas y grupos locales de los equipos cliente.

    En este escenario utilizaremos nombres de usuario diferenciados y rangos numéricos distintos de los empleados en nuestras prácticas anteriores.

    Si existen grupos locales con los mismos nombres que los grupos LDAP, deberán revisarse también esas coincidencias antes de integrar los clientes.

### Creación de un grupo LDAP

Como ejemplo, crearemos el grupo correspondiente al departamento de Administración.

Archivo `grupo-administracion.ldif`:

```ldif
dn: cn=administracion,ou=grupos,dc=migration,dc=test
objectClass: posixGroup
cn: administracion
gidNumber: 5001
```

La entrada contiene el nombre del grupo y el identificador numérico que utilizarán los sistemas cliente.

### Creación de una cuenta LDAP

Antes de definir la cuenta, podemos generar un hash de la contraseña mediante:

```bash
slappasswd
```

El sistema solicita una contraseña y genera una representación mediante hash que puede incorporarse al atributo `userPassword`.

Archivo `usuario-blanca.ldif`:

```ldif
dn: uid=blanca.ldap,ou=usuarios,dc=migration,dc=test
objectClass: inetOrgPerson
objectClass: posixAccount
objectClass: shadowAccount
cn: Blanca
sn: Pacheco
uid: blanca.ldap
uidNumber: 10001
gidNumber: 5001
homeDirectory: /home/blanca.ldap
loginShell: /bin/bash
userPassword: SUSTITUIR_POR_HASH_GENERADO
```

El valor `SUSTITUIR_POR_HASH_GENERADO` debe reemplazarse por la salida completa de `slappasswd` antes de importar el archivo.

| Atributo | Función |
| :--- | :--- |
| `cn` | Nombre común del usuario. |
| `sn` | Apellidos. |
| `uid` | Nombre de acceso. |
| `uidNumber` | Identificador numérico del usuario. |
| `gidNumber` | Identificador numérico del grupo principal. |
| `homeDirectory` | Ruta del directorio personal. |
| `loginShell` | Shell de inicio de sesión. |
| `userPassword` | Información utilizada para la autenticación. |

!!! danger "Protección de las credenciales"

    No deben publicarse contraseñas reales ni hashes de usuarios en repositorios GitHub, capturas de pantalla o documentación compartida.

    Los hashes generados para los archivos LDIF también deben tratarse como información sensible.

### Incorporación de las entradas

Primero incorporaremos el grupo y posteriormente la cuenta:

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f grupo-administracion.ldif
```

```bash
ldapadd -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" \
  -W -f usuario-blanca.ldif
```

Podemos repetir el procedimiento para los demás departamentos y empleados, utilizando los identificadores correspondientes.

## Consulta y administración del directorio

Las herramientas LDAP permiten realizar búsquedas y gestionar las entradas almacenadas.

Por ejemplo, para localizar una cuenta determinada:

```bash
ldapsearch -x -H ldap://localhost \
  -D "cn=admin,dc=migration,dc=test" -W \
  -b "ou=usuarios,dc=migration,dc=test" \
  "(uid=blanca.ldap)" uid uidNumber gidNumber homeDirectory
```

La consulta utiliza un filtro para localizar la entrada cuyo atributo `uid` corresponde al usuario indicado.

| Herramienta | Finalidad |
| :--- | :--- |
| `ldapadd` | Incorporar nuevas entradas. |
| `ldapsearch` | Consultar información del directorio. |
| `ldapmodify` | Modificar entradas existentes. |
| `ldapdelete` | Eliminar entradas. |
| `ldappasswd` | Gestionar contraseñas mediante operaciones LDAP. |
| `ldapwhoami` | Comprobar la identidad asociada a una conexión autenticada. |
| `slappasswd` | Generar hashes de contraseña. |

Estas herramientas permiten administrar las identidades de los empleados desde el directorio centralizado.

## Integración de los clientes Linux

Crear usuarios en OpenLDAP no implica que los equipos cliente puedan utilizarlos automáticamente.

Es necesario configurar los mecanismos que permiten consultar el directorio y autenticar a los usuarios.

### NSS y PAM

| Componente | Función |
| :--- | :--- |
| NSS (Name Service Switch) | Permite consultar información de usuarios, grupos y otras bases de datos del sistema. |
| PAM (Pluggable Authentication Modules) | Gestiona mecanismos de autenticación, cuentas, contraseñas y sesiones. |
| `nslcd` | Facilita la comunicación de los módulos NSS y PAM con el servidor LDAP. |

```mermaid
flowchart TD
    A["Equipo cliente Debian"]
    A --> B["NSS - Consulta de identidades"]
    A --> C["PAM - Autenticación y sesiones"]
    B --> D["nslcd"]
    C --> D
    D --> E["Servidor OpenLDAP"]
```

Esta integración permite que Linux utilice información del directorio sin necesidad de crear previamente todas las cuentas en los archivos locales de cada equipo.

### Instalación de los paquetes cliente

En el equipo cliente instalaremos:

```bash
sudo apt update
sudo apt install ldap-utils libnss-ldapd libpam-ldapd
```

| Paquete | Función |
| :--- | :--- |
| `ldap-utils` | Herramientas para consultar el directorio. |
| `libnss-ldapd` | Integración de las identidades LDAP con NSS. |
| `libpam-ldapd` | Integración de LDAP con PAM. |
| `nslcd` | Servicio utilizado por los módulos anteriores, instalado como dependencia. |

Durante la configuración se indicarán los parámetros del directorio:

| Parámetro | Valor de referencia |
| :--- | :--- |
| URI del servidor | `ldap://ldap.migration.test` |
| Base de búsqueda | `dc=migration,dc=test` |
| Bases de datos NSS | `passwd` y `group` |
| Seguridad del transporte | TLS |

El cliente debe disponer de conectividad con el servidor y poder resolver correctamente su nombre.

Los parámetros de conexión de `nslcd` se almacenan principalmente en `/etc/nslcd.conf`.

### Configuración de NSS

El archivo `/etc/nsswitch.conf` establece las fuentes de información utilizadas por el sistema.

La configuración puede incluir LDAP como fuente adicional de usuarios y grupos.

Ejemplo simplificado:

```text
passwd: files ldap
group:  files ldap
```

Estas líneas son orientativas. Deben conservarse las demás fuentes necesarias que existan en la configuración original del sistema.

De esta forma, Linux puede consultar tanto las cuentas locales como las almacenadas en el directorio.

### Configuración de PAM y directorios personales

La herramienta `pam-auth-update` permite gestionar los perfiles de integración con PAM.

```bash
sudo pam-auth-update
```

Deberá comprobarse que el perfil de autenticación LDAP está habilitado, conservando también la autenticación local.

Podemos habilitar la opción de creación del directorio personal al iniciar sesión:

```text
Create home directory on login
```

Esta opción utiliza el módulo `pam_mkhomedir`, que permite generar el directorio personal de un usuario cuando inicia sesión por primera vez, si todavía no existe.

!!! note "Identidad centralizada y almacenamiento"

    OpenLDAP centraliza la información de identidad, pero no almacena automáticamente los documentos personales de los empleados.

    Para disponer de los mismos archivos desde diferentes equipos serían necesarios mecanismos adicionales de almacenamiento compartido, como NFS o Samba.

## Comprobaciones de funcionamiento

Una vez configurado el servidor, el cliente y la protección TLS, podemos realizar diferentes comprobaciones.

### Consulta del directorio desde el cliente

```bash
ldapsearch -x -ZZ -H ldap://ldap.migration.test \
  -b "dc=migration,dc=test" "(uid=blanca.ldap)" uid
```

Esta consulta comprueba la comunicación con el servidor y la búsqueda de entradas, siempre que las reglas de acceso permitan consultar esa información.

### Resolución de usuarios y grupos

```bash
getent passwd blanca.ldap
getent group 5001
id blanca.ldap
```

Estas consultas permiten verificar que el sistema cliente puede resolver los identificadores y atributos de la cuenta LDAP.

Podemos comparar el resultado con una búsqueda en el archivo local:

```bash
grep '^blanca.ldap:' /etc/passwd
```

Si la cuenta únicamente existe en el directorio LDAP, `getent` podrá localizarla aunque no exista una entrada correspondiente en `/etc/passwd`.

Esta diferencia está relacionada con los conceptos estudiados en el apartado de [identificación y consulta de usuarios](../usuarios-permisos/usuarios/identificacion.md).

### Comprobación de las credenciales

Una consulta mediante `getent` no demuestra por sí sola que la autenticación funcione correctamente.

Para comprobar las credenciales directamente frente al directorio podemos utilizar:

```bash
ldapwhoami -x -ZZ -H ldap://ldap.migration.test \
  -D "uid=blanca.ldap,ou=usuarios,dc=migration,dc=test" -W
```

Finalmente, desde una cuenta ordinaria del cliente podemos probar el inicio de una shell con la cuenta LDAP:

```bash
su - blanca.ldap
```

Si la autenticación se realiza correctamente, podremos comprobar su identidad y entorno:

```bash
whoami
id
pwd
echo $HOME
```

```mermaid
flowchart TD
    A["Servidor LDAP disponible"] --> B["Consulta mediante ldapsearch"]
    B --> C["Resolución mediante getent"]
    C --> D["Comprobación de credenciales"]
    D --> E["Inicio de sesión mediante PAM"]
    E --> F["Verificación del entorno personal"]
```

## Seguridad en las comunicaciones LDAP

Las comunicaciones entre los equipos cliente y el servidor deben protegerse para evitar la exposición de credenciales e información del directorio.

LDAP admite mecanismos de protección mediante TLS.

| Modalidad | Puerto habitual | Características |
| :--- | :--- | :--- |
| LDAP | 389 | Comunicación LDAP que requiere protección adicional para garantizar la confidencialidad. |
| LDAP con StartTLS | 389 | Establece una comunicación protegida mediante TLS. |
| LDAPS | 636 | Establece TLS desde el inicio de la conexión. |

La opción `-ZZ` de las herramientas LDAP exige que la negociación StartTLS se complete correctamente.

Para utilizarla es necesario configurar previamente los certificados del servidor y establecer la confianza correspondiente en los clientes.

!!! warning "Seguridad del directorio"

    En un entorno empresarial no deben transmitirse credenciales mediante conexiones LDAP sin protección.

    También deben configurarse adecuadamente los controles de acceso al directorio, proteger las cuentas administrativas y evitar que los usuarios puedan consultar información que no necesitan.

    La configuración completa de certificados, reglas de acceso y políticas de contraseña queda fuera del alcance de este ejemplo introductorio.

## Autenticación y autorización

Es importante diferenciar dos conceptos fundamentales.

| Concepto | Pregunta que responde |
| :--- | :--- |
| Identificación | ¿Qué usuario pretende acceder al sistema? |
| Autenticación | ¿Puede demostrar que es quien afirma ser? |
| Autorización | ¿Qué operaciones puede realizar sobre los recursos? |

```mermaid
flowchart LR
    A["Empleado"] --> B["Identificación"]
    B --> C["Autenticación"]
    C --> D["Autorización"]
    D --> E["Acceso al recurso"]
```

OpenLDAP puede formar parte de los mecanismos de identificación y autenticación de los empleados.

Los permisos de los recursos, como los gestionados mediante `chmod` y `chown`, continúan siendo necesarios para controlar las operaciones autorizadas sobre los archivos y directorios.

## Ventajas y consideraciones empresariales

| Ventajas | Aspectos que deben tenerse en cuenta |
| :--- | :--- |
| Gestión centralizada de identidades. | Dependencia de la disponibilidad del directorio. |
| Mayor coherencia de usuarios y grupos. | Planificación de identificadores UID y GID. |
| Simplificación de altas y bajas. | Protección de las comunicaciones. |
| Integración de diferentes equipos. | Configuración de NSS y PAM en los clientes. |
| Administración organizada de las identidades. | Copias de seguridad y mantenimiento del servicio. |

La incorporación de OpenLDAP permite plantear una transición desde la administración individual de equipos hacia un modelo empresarial en el que las identidades se gestionan de manera coordinada.

## Documentación de consulta

- [Documentación oficial de OpenLDAP](https://www.openldap.org/doc/)
- [Integración LDAP y NSS en Debian](https://wiki.debian.org/LDAP/NSS)
- [Integración LDAP y PAM en Debian](https://wiki.debian.org/LDAP/PAM)
- [Manuales de Debian](https://manpages.debian.org/)

[Volver a Administración del sistema](index.md)
[Continuar con redes y seguridad](../redes-seguridad/index.md)