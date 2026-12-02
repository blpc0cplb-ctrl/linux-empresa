# Privilegios administrativos

En Linux existen operaciones que requieren privilegios especiales, como crear usuarios, instalar programas, modificar archivos de configuración o administrar servicios del sistema.

La separación entre las tareas ordinarias y las administrativas constituye una medida fundamental de seguridad.

## El usuario root

El usuario `root` es la cuenta tradicional de administración de Linux y dispone del UID 0.

Puede realizar operaciones que normalmente están restringidas para los usuarios ordinarios.

| Usuario ordinario | Usuario root |
| :--- | :--- |
| Trabaja con permisos limitados. | Dispone de privilegios administrativos. |
| Utiliza los recursos autorizados. | Puede administrar los recursos del sistema. |
| Realiza tareas habituales de trabajo. | Gestiona usuarios, servicios y configuraciones. |

En un entorno empresarial, no resulta recomendable utilizar permanentemente la cuenta `root` para realizar tareas cotidianas.

## Administración mediante sudo

El comando `sudo` permite ejecutar operaciones con la identidad y los privilegios de otro usuario, normalmente `root`, siempre que exista autorización para ello.

Durante nuestras prácticas hemos utilizado esta herramienta en operaciones como:

```bash
sudo adduser ana
sudo groupadd administracion
sudo chown blanca:administracion /srv/migration/administracion
sudo chmod 770 /srv/migration/administracion
```

De esta forma, podemos trabajar habitualmente con una cuenta ordinaria y elevar los privilegios cuando una operación administrativa lo requiere.

## Consulta de las autorizaciones

El comando `sudo -l` permite consultar qué operaciones puede realizar el usuario mediante `sudo`.

```bash
sudo -l
```

![Consulta de los privilegios administrativos](../imagenes/usuarios_permisos/usuarios/comprobarPrivilAdministvos.png)

En nuestro laboratorio, el usuario `migration` dispone de la siguiente autorización:

```text
(ALL : ALL) ALL
```

| Elemento | Significado |
| :--- | :--- |
| Primer `ALL` | Puede ejecutar comandos como cualquier usuario. |
| Segundo `ALL` | Puede utilizar cualquier grupo de ejecución autorizado por la regla. |
| Último `ALL` | Puede ejecutar cualquier comando. |

Esta configuración concede privilegios administrativos amplios a nuestra cuenta de laboratorio.

## Diferencia entre pertenecer a sudo y utilizar sudo

La pertenencia al grupo `sudo` no significa que el usuario disponga permanentemente de los privilegios de `root`.

Durante las prácticas de permisos, intentamos consultar el informe de Administración desde la cuenta `migration`.

```bash
ls -l /srv/migration/administracion/informe.txt
```

```text
ls: no se puede acceder a '/srv/migration/administracion/informe.txt': Permiso denegado
```

El sistema denegó el acceso porque `migration` no era propietario del directorio ni pertenecía al grupo `administracion`.

Al utilizar `sudo`, pudimos realizar la consulta con los privilegios necesarios.

```bash
sudo ls -l /srv/migration/administracion/informe.txt
```

![Consulta del documento utilizando sudo](../imagenes/usuarios_permisos/propiedad_permisos/modificacionPermisosSimbolicos.png)

```mermaid
flowchart TD
    A["Usuario migration"] --> B["ls -l"]
    A --> C["sudo ls -l"]
    B --> D["Permisos ordinarios"]
    C --> E["Privilegios elevados"]
    D --> F["Acceso denegado"]
    E --> G["Acceso autorizado"]
```

Este resultado demuestra que los privilegios administrativos deben utilizarse expresamente cuando son necesarios.

## Diferencia entre su y sudo

En apartados anteriores hemos utilizado también el comando `su` para cambiar de identidad.

| Comando | Finalidad |
| :--- | :--- |
| `su - usuario` | Iniciar una shell con la identidad de otro usuario. |
| `sudo comando` | Ejecutar una operación concreta con los privilegios autorizados. |
| `sudo -l` | Consultar las autorizaciones disponibles. |

Ambas herramientas permiten trabajar con diferentes identidades, pero responden a necesidades distintas.

## Configuración de las autorizaciones administrativas

Las autorizaciones de `sudo` se gestionan principalmente mediante el archivo `/etc/sudoers` y los archivos adicionales del directorio `/etc/sudoers.d/`.

Cuando sea necesario modificar estas configuraciones, debe utilizarse una herramienta como `visudo`, que comprueba la sintaxis antes de guardar los cambios.

### Delegación de tareas administrativas

En una organización no todos los empleados del departamento técnico necesitan disponer de privilegios administrativos completos.

Las reglas de `sudo` permiten establecer qué usuarios o grupos pueden ejecutar determinadas operaciones y con qué identidad deben realizarlas.

Para consultar o modificar estas autorizaciones de forma controlada se utiliza:

```bash
sudo visudo
```

Esta herramienta comprueba la sintaxis de la configuración y ayuda a evitar errores que puedan impedir el acceso administrativo.

La delegación de tareas concretas permite aplicar el principio de mínimo privilegio sin conceder acceso ilimitado al sistema.

!!! warning "Configuración administrativa"

    Una modificación incorrecta de las autorizaciones puede impedir la realización de tareas administrativas o conceder privilegios innecesarios.

    En nuestro laboratorio conservaremos la configuración existente.

## Principio de mínimo privilegio

El principio de mínimo privilegio establece que cada usuario debe disponer únicamente de los permisos necesarios para realizar sus funciones.

En nuestra empresa simulada, las responsabilidades se distribuyen de la siguiente manera:

| Cuenta | Función | Privilegios |
| :--- | :--- | :--- |
| `migration` | Administración del laboratorio | Autorización administrativa mediante sudo. |
| `blanca` | Administración empresarial | Cuenta ordinaria con acceso departamental. |
| `alberto` | Soporte técnico | Cuenta ordinaria con acceso departamental. |
| `ana` | Recursos Humanos | Cuenta ordinaria con acceso departamental. |

La pertenencia a un departamento empresarial no implica necesariamente disponer de privilegios administrativos sobre el sistema operativo.

## Buenas prácticas

- Utilizar cuentas ordinarias para el trabajo cotidiano.
- Emplear `sudo` únicamente cuando sea necesario.
- Evitar compartir cuentas administrativas.
- Revisar periódicamente las autorizaciones concedidas.
- Comprobar los comandos antes de ejecutarlos con privilegios elevados.

Una correcta administración de identidades, grupos, propiedad y permisos permite establecer una base segura para la incorporación de Linux a un entorno empresarial.

[Volver a Usuarios, grupos y permisos](index.md)
[Continuar con la administración del sistema](../administracion/index.md)