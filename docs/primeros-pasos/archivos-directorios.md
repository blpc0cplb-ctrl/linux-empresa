# Gestión de archivos y directorios

En este capítulo aprenderemos a organizar y gestionar archivos y directorios mediante comandos de Linux.

---


## Crear archivos y directorios

En Linux disponemos de comandos directos desde la terminal para generar carpetas (directorios) y ficheros vacíos sin necesidad de utilizar el gestor gráfico de archivos.

* **`mkdir` (*Make Directory*):** Crea uno o varios directorios nuevos.
* **`touch`:** Crea un archivo vacío si no existe, o actualiza su fecha y hora de modificación si ya existe.

```bash
# Crear un directorio sencillo
mkdir informes

# Crear una estructura completa de carpetas anidadas (-p crea las rutas padre si no existen)
mkdir -p proyectos/2026/migracion-linux/documentacion

# Crear uno o varios archivos vacíos a la vez
touch acta_reunion.txt notas.md presupuesto.csv
```

??? tip "Creación rápida de múltiples carpetas por departamento"
    Puedes combinar llaves `{}` en Bash para generar toda la estructura de una empresa en un solo comando:
    ```bash
    mkdir -p empresa/{administracion,redes,soporte,seguridad}
    ```

---


## Copiar archivos y directorios

Para duplicar ficheros o realizar copias de seguridad rápidas antes de modificar una configuración importante, utilizamos el comando **`cp`** (*copy*).

| Comando | Acción que realiza |
| :--- | :--- |
| `cp origen destino` | Copia un archivo a otra ubicación o con otro nombre. |
| `cp -r carpeta_origen carpeta_destino` | Copia un directorio completo de forma **recursiva**, incluyendo todo el contenido que está dentro de la carpeta. |
| `cp -i origen destino` | Pide confirmación antes de sobrescribir un archivo existente. |
| `cp -p origen destino` | Conserva los permisos, propietario y fechas originales. |

```bash
# Hacer una copia de seguridad de un archivo antes de editarlo
cp informe.txt informe.txt.bak

# Copiar un archivo dentro de otro directorio
cp presupuesto.csv proyectos/2026/

# Copiar una carpeta entera y todo su contenido
cp -r proyectos/ backup_proyectos/
```

---

## Mover y renombrar elementos
En Linux, mover un archivo de carpeta y cambiarle el nombre se realiza con el mismo comando: **`mv`** (*move*).

```bash
# Renombrar un archivo en la misma carpeta
mv textoprueba.txt textoprueba_final.txt

# Renombrar un directorio
mv informes/ informes_2026/

# Mover un archivo a otra ruta
mv presupuesto.csv proyectos/2026/

# Mover varios archivos a la vez hacia una carpeta
mv *.txt informes_2026/
```

!!! info "Diferencia entre `cp` y `mv`"
    Mientras que `cp` mantiene el elemento original y genera un duplicado, `mv` traslada el elemento original a su nueva ubicación o le cambia su identificador sin duplicar espacio en disco.

---

## Consultar y editar archivos

Para leer el contenido de ficheros de texto, registros (*logs*) o archivos de configuración sin tener que abrir aplicaciones pesadas, Linux ofrece varias herramientas directamente desde la consola:

![Ejemplo de uso del comando cat en la terminal](../imagenes/terminal/terminal-cat.png)

*Figura 1. Ejemplo de uso del comando cat en la terminal.*

### Comandos de lectura rápida

* **`cat`:** Muestra todo el contenido del archivo de golpe en pantalla.
* **`head -n 10 archivo`:** Muestra las primeras 10 líneas de un fichero (útil para revisar cabeceras o configuraciones iniciales).
* **`tail -n 10 archivo`:** Muestra las últimas 10 líneas de un fichero (ideal para consultar eventos recientes en registros).
* **`journalctl`:** Consulta los registros del sistema gestionados por `systemd-journald` (especialmente útil en distribuciones modernas donde no existe `/var/log/syslog`).

```bash
# Ver el contenido completo de un fichero corto
cat notas.md

# Mostrar las primeras 10 líneas de un archivo de configuración
head -n 10 /etc/passwd

# Ver las últimas 15 líneas de un registro en /var/log. Debe existir para poder comprobarlo
tail -n 15 /var/log/auth.log

# Mostrar las últimas 10 entradas del registro del sistema sin paginador interactivo
journalctl -n 10 --no-pager

# Consultar las últimas 15 líneas de un servicio concreto (ejemplo: ssh)
sudo journalctl -u ssh -n 15 --no-pager
```

!!! info "Nota sobre `/var/log` y `/var/log/syslog`"
    En el directorio `/var/log` se almacenan los registros del sistema (como `auth.log` o `dpkg.log` cuando el sistema los genera). En distribuciones recientes sin `rsyslog`, `/var/log/syslog` puede no existir y conviene usar `journalctl -n 10 --no-pager` (`-n` limita las líneas y `--no-pager` evita el visor interactivo).

![Ejemplo de Journal CTL](../imagenes/terminal/terminal-journalctl.png)

*Figura 2. Ejemplo de uso del comando journalctl en la terminal*

### Edición desde la terminal con `nano`

Para modificar archivos de texto o configuración directamente desde la consola, **`nano`** es el editor más sencillo e intuitivo:

```bash
nano notas.md
```

* **Guardar cambios:** Pulsa `Ctrl + O` y confirma con `Enter`.
* **Salir del editor:** Pulsa `Ctrl + X`.

---


## Buscar archivos y directorios

Conforme ampliamos la cantidad de directorios de nuestro sistema, localizar un documento concreto o encontrar texto dentro de los archivos es mucho más rápido desde la terminal:

1. **`find`:** Busca archivos y carpetas por nombre, tamaño, tipo o fecha dentro de una ruta.
2. **`grep`:** Busca cadenas de texto concretas **dentro** del contenido de los archivos.

```bash
# Buscar todos los archivos .pdf dentro de la carpeta /home
find /home -name "*.pdf"

# Buscar directorios llamados "backup"
find / -type d -name "backup" 2>/dev/null

# Buscar la palabra "servidor" dentro de todos los archivos .md. 
# Ignoramos las mayúsculas y minúsculas utilizando -i justo después del comando utilizado. Utilizamos -r para buscar de forma recursiva, como explicamos en las copias de directorios.
grep -r -i "servidor" docs/
```

---

## Eliminar archivos y directorios

Para borrar elementos que ya no son necesarios utilizamos **`rm`** (*remove*) y **`rmdir`** (*remove directory*).

```bash
# Eliminar un archivo concreto
rm prueba.txt

# Eliminar un directorio únicamente si está completamente vacío
rmdir carpeta_vacia/

# Eliminar un directorio junto con todo su contenido de forma recursiva
rm -r backup_proyectos/
```

!!! danger "Máxima precaución con `rm -rf`"
    En Linux **no existe una papelera de reciclaje en la terminal**: todo lo que borres con `rm` se elimina de forma permanente. Evita ejecutar `rm -rf` sin verificar antes con `pwd` y `ls` en qué ruta exacta te encuentras.

---

## Actividad práctica empresarial
