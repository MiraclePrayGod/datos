# EVALUACIÓN PRÁCTICA DE SISTEMAS OPERATIVOS

---

**Universidad:** [Nombre de la Universidad]  
**Asignatura:** Sistemas Operativos  
**Estudiante:** [Nombre del Estudiante]  
**Código:** [Código del Estudiante]  
**Docente:** [Nombre del Docente]  
**Fecha de Presentación:** 31 de octubre de 2025

---

## TABLA DE CONTENIDOS

1. [Gestión de Usuarios](#tema-1-gestión-de-usuarios-5-puntos)
2. [Gestión de Archivos](#tema-2-gestión-de-archivos-5-puntos)
3. [Gestión de Procesos](#tema-3-gestión-de-procesos-5-puntos)
4. [Gestión de Memoria](#tema-4-gestión-de-memoria-5-puntos)
5. [Resumen de Puntuación](#resumen-de-puntuación)

---

## TEMA 1: GESTIÓN DE USUARIOS (5 PUNTOS)

### 1.1. Creación y Administración Básica de Usuarios (2 puntos)

#### Objetivo
Demostrar la capacidad de crear y administrar usuarios y grupos en un sistema Linux, incluyendo la verificación de las operaciones realizadas.

#### Tareas Requeridas
- Crear un nuevo usuario llamado `usuario1xx` con contraseña `so20251`
- Crear un grupo llamado `adminSOxx` y agregar a `usuario1xx` a ese grupo
- Verificar que el usuario fue agregado correctamente al grupo

#### Desarrollo y Evidencia

**Paso 1: Creación del Usuario `usuario1oldan`**

```bash
$ sudo adduser usuario1oldan
```

Salida del comando:
```
Adding user `usuario1oldan` ...
Adding new group `usuario1oldan' (1142) ...
Adding new user `usuario1oldan' (1142) with group `usuario1oldan (1142)' ...
Creating home directory `/home/usuario1oldan' ...
Copying files from `/etc/skel' ...
New password: 
Retype new password: 
passwd: password updated successfully
```

Información adicional del usuario:
```
Changing the user information for usuario1oldan
Enter the new value, or press ENTER for the default
    Full Name []: usuario1oldan mayhuire
    Room Number []: 1
    Work Phone []: 47532
    Home Phone []: 77453
    Other []:
Is the information correct? [Y/n] y
Adding new user `usuario1oldan` to supplemental / extra groups `users' ...
Adding user `usuario1oldan' to group `users' ...
```

**Resultado:** El usuario `usuario1oldan` ha sido creado exitosamente con la contraseña especificada `so20251`. El sistema automáticamente creó un grupo principal con el mismo nombre del usuario y un directorio home en `/home/usuario1oldan`.

---

**Paso 2: Creación del Grupo `adminS0dan`**

```bash
$ sudo groupadd adminS0dan
```

**Resultado:** El grupo `adminS0dan` ha sido creado correctamente en el sistema.

---

**Paso 3: Agregar Usuario al Grupo y Verificación**

```bash
$ sudo usermod -aG adminS0dan usuario1oldan
$ groups usuario1oldan
```

Salida del comando:
```
usuario1oldan : users adminS0dan
```

**Resultado:** El usuario `usuario1oldan` ha sido agregado exitosamente al grupo `adminS0dan`. La verificación mediante el comando `groups` confirma que el usuario pertenece ahora a los grupos `users` y `adminS0dan`.

#### Conclusión de la Sección
Se completaron satisfactoriamente todas las tareas relacionadas con la creación de usuarios y grupos, demostrando el dominio de los comandos `adduser`, `groupadd`, `usermod` y `groups`.

---

### 1.2. Permisos de Acceso (3 puntos)

#### Objetivo
Demostrar la capacidad de gestionar permisos de archivos y directorios en Linux utilizando los comandos `chmod`, `chown` y verificar los cambios mediante `ls -l`.

#### Tareas Requeridas
- Crear una carpeta en `/home` llamada `proyectoSOxx`
- Dentro, crear un archivo `informe.txt` con el texto: "Evaluación práctica de Sistemas Operativos"
- Asignar permisos para que solo el usuario `usuario1` pueda leer y escribir el archivo, y el grupo `adminSOxx` solo pueda leerlo
- Verificar los permisos con `ls -l`

#### Desarrollo y Evidencia

**Paso 1: Creación de la Carpeta y el Archivo**

```bash
$ nano informe.txt
$ sudo nano informe.txt
```

Contenido del archivo creado:
```
"Evaluación práctica de Sistemas Operativos".
```

**Paso 2: Verificación del contenido del archivo**

```bash
$ cat informe.txt
```

Salida:
```
"Evaluación práctica de Sistemas Operativos".
```

**Resultado:** Se ha creado correctamente el archivo `informe.txt` dentro del directorio `/home/proyectoS0dan` con el contenido especificado.

---

**Paso 3: Asignación de Permisos**

Cambio de propietario y grupo del archivo:
```bash
$ sudo chown usuario1oldan:adminS0dan informe.txt
```

**Resultado:** Se ha establecido exitosamente el propietario como `usuario1oldan` y el grupo como `adminS0dan`.

Asignación de permisos mediante notación octal:
```bash
$ sudo chmod 640 informe.txt
```

**Análisis de la Configuración de Permisos (640):**

| Entidad | Notación Octal | Notación Simbólica | Permisos Otorgados |
|---------|----------------|-------------------|-------------------|
| Usuario (usuario1oldan) | 6 | rw- | Lectura y Escritura |
| Grupo (adminS0dan) | 4 | r-- | Solo Lectura |
| Otros | 0 | --- | Sin permisos |

**Resultado:** Los permisos han sido configurados correctamente según los requerimientos especificados.

---

**Paso 4: Verificación de Permisos**

```bash
$ ls -l
```

Salida del sistema:
```
total 4
-rw-r----- 1 usuario1oldan adminS0dan 53 Oct 31 14:18 informe.txt
```

**Interpretación de la Salida del Comando `ls -l`:**

| Elemento | Valor | Descripción |
|----------|-------|-------------|
| Tipo y Permisos | -rw-r----- | Archivo regular con permisos 640 |
| Enlaces | 1 | Número de enlaces duros |
| Propietario | usuario1oldan | Usuario dueño del archivo |
| Grupo | adminS0dan | Grupo propietario |
| Tamaño | 53 bytes | Tamaño del archivo |
| Fecha | Oct 31 14:18 | Última modificación |
| Nombre | informe.txt | Nombre del archivo |

**Desglose de Permisos (-rw-r-----):**
- **Primer carácter (-)**: Indica que es un archivo regular
- **rw-**: Usuario propietario tiene permisos de lectura y escritura
- **r--**: Grupo propietario tiene permiso de solo lectura
- **---**: Otros usuarios no tienen permisos

#### Conclusión de la Sección
Se ha demostrado exitosamente la capacidad de configurar y verificar permisos de archivos en Linux. Los permisos establecidos cumplen con los requisitos especificados, garantizando que el usuario `usuario1oldan` tenga control total sobre el archivo, mientras que el grupo `adminS0dan` solo puede leerlo.

---

## TEMA 2: GESTIÓN DE ARCHIVOS (5 PUNTOS)

### 2.1. Manipulación de Archivos y Directorios (2 puntos)

#### Objetivo
Demostrar competencia en la creación de estructuras jerárquicas de directorios y en la manipulación de archivos mediante operaciones de copia y movimiento.

#### Tareas Requeridas
- Crear una estructura de directorios:
```
/home/usuario1/documentos/
├── proyectos/
├── respaldos/
└── informes/
```
- Copiar el archivo `informe.txt` al directorio `respaldos/` y mostrarlo con `cat`
- Mover el archivo original a `proyectos/`

#### Desarrollo y Evidencia

**Paso 1: Creación de la Estructura Jerárquica de Directorios**

Creación de los directorios faltantes:
```bash
$ sudo mkdir -p /home/usuario1oldan/documentos/informes
$ sudo mkdir -p /home/usuario1oldan/documentos/respaldos
```

Verificación de la estructura completa:
```bash
$ sudo tree /home/usuario1oldan/documentos/
```

Salida:
```
/home/usuario1oldan/documentos/
├── informes
├── proyectos
└── respaldos

4 directories, 0 files
```

![Figura 1: Estructura de directorios creada](imagenes/image (1).png)

**Resultado:** Se ha creado exitosamente la estructura jerárquica completa con los tres subdirectorios especificados (informes, proyectos y respaldos) dentro del directorio principal `/home/usuario1oldan/documentos/`. El comando `tree` permite visualizar de manera clara la estructura creada.

---

**Paso 2: Operaciones de Copia y Movimiento de Archivos**

> **Nota:** Esta sección está pendiente de desarrollo. Se deben ejecutar los siguientes comandos:
> ```bash
> $ sudo cp informe.txt /home/usuario1oldan/documentos/respaldos/
> $ cat /home/usuario1oldan/documentos/respaldos/informe.txt
> $ sudo mv informe.txt /home/usuario1oldan/documentos/proyectos/
> ```

#### Conclusión de la Sección
Se demostró la capacidad de crear estructuras de directorios complejas utilizando el parámetro `-p` de `mkdir`, que permite crear directorios padres de forma recursiva.

---

### 2.2. Búsqueda y Compresión (3 puntos)

#### Objetivo
Demostrar el manejo de herramientas de búsqueda de archivos y técnicas de compresión, fundamentales para la gestión eficiente del sistema de archivos.

#### Tareas Requeridas
- Encontrar todos los archivos con extensión `.txt` dentro de `/home/usuario1/` y guardar la lista en un archivo `listado.txt`
- Comprimir toda la carpeta `documentos` en un archivo `documentos.tar.gz` o `documentos.zip`
- Mostrar el contenido del archivo comprimido sin descomprimirlo

#### Desarrollo y Evidencia

> **Nota:** Esta sección está pendiente de desarrollo. Se recomienda utilizar los siguientes comandos:
> 
> **Búsqueda de archivos:**
> ```bash
> $ find /home/usuario1oldan/ -name "*.txt" > listado.txt
> $ cat listado.txt
> ```
> 
> **Compresión de directorios:**
> ```bash
> $ tar -czf documentos.tar.gz /home/usuario1oldan/documentos/
> ```
> 
> **Visualización del contenido:**
> ```bash
> $ tar -tzf documentos.tar.gz
> ```

---

## TEMA 3: GESTIÓN DE PROCESOS (5 PUNTOS)

### 3.1. Monitoreo y Control de Procesos (3 puntos)

#### Objetivo
Desarrollar habilidades en el monitoreo y gestión de procesos del sistema, incluyendo la capacidad de listar, filtrar y analizar información sobre procesos en ejecución.

#### Tareas Requeridas
- Listar procesos en ejecución
- Filtrar y mostrar información específica de procesos

#### Desarrollo y Evidencia

> **Nota:** Esta sección está pendiente de desarrollo. Se recomienda documentar los siguientes comandos:
> 
> **Listado de procesos:**
> ```bash
> $ ps aux
> $ ps -ef
> $ top
> ```
> 
> **Filtrado de procesos específicos:**
> ```bash
> $ ps aux | grep [nombre_proceso]
> $ pgrep -l [nombre_proceso]
> ```

---

### 3.2. Prioridades y Consumo de CPU (2 puntos)

#### Objetivo
Demostrar la capacidad de gestionar prioridades de procesos mediante el ajuste de valores de niceness, lo cual afecta directamente la asignación de recursos del sistema.

#### Tareas Requeridas
- Ejecutar un proceso que consuma CPU: `yes > /dev/null &`
- Cambiar su prioridad para que tenga una prioridad más baja (menor uso de CPU)
- Verificar el cambio usando `top` o `htop`

#### Desarrollo y Evidencia

> **Nota:** Esta sección está pendiente de desarrollo. Se recomienda documentar:
> 
> **Ejecución del proceso:**
> ```bash
> $ yes > /dev/null &
> $ ps -l
> ```
> 
> **Modificación de prioridad:**
> ```bash
> $ renice +10 [PID]
> $ top
> ```
> 
> **Explicación:** El comando `renice` modifica el valor de niceness del proceso. Valores más altos (+19) indican menor prioridad, mientras que valores más bajos (-20) indican mayor prioridad.

---

## TEMA 4: GESTIÓN DE MEMORIA (5 PUNTOS)

### 4.1. Visualización del Uso de Memoria (2 puntos)

#### Objetivo
Desarrollar competencias en el monitoreo y análisis de la utilización de memoria del sistema mediante diferentes herramientas de línea de comandos.

#### Tareas Requeridas
- Mostrar la memoria total, usada y libre del sistema con dos comandos distintos (`free -h` y `vmstat`)
- Explicar brevemente qué indica el campo "buff/cache"

#### Desarrollo y Evidencia

> **Nota:** Esta sección está pendiente de desarrollo. Se recomienda ejecutar:
> 
> ```bash
> $ free -h
> $ vmstat
> $ vmstat -s
> ```

#### Explicación del Campo "buff/cache"

El campo **buff/cache** representa la memoria utilizada por el kernel de Linux para:

- **Buffers**: Memoria utilizada para almacenar metadatos de bloques del sistema de archivos (inodos, estructuras de directorios).
- **Cache**: Memoria utilizada para cachear el contenido de archivos leídos del disco.

Esta memoria es considerada "disponible" porque el sistema puede liberarla inmediatamente si las aplicaciones necesitan más RAM. Es una optimización que mejora significativamente el rendimiento del sistema al evitar lecturas repetidas del disco.

---

### 4.2. Simulación de Carga de Memoria (3 puntos)

#### Objetivo
Analizar el comportamiento del sistema de gestión de memoria ante la creación de archivos de gran tamaño, observando el impacto en la memoria caché.

#### Tareas Requeridas
- Crear un archivo de 100 MB usando el comando `dd`:
```bash
dd if=/dev/zero of=archivo_grande.bin bs=1M count=100
```
- Observar el uso de memoria antes y después de ejecutar el comando (usar `free -h`)
- Explicar brevemente lo que sucede en términos de uso de memoria y caché

#### Desarrollo y Evidencia

> **Nota:** Esta sección está pendiente de desarrollo. Se recomienda:
> 
> **Antes de crear el archivo:**
> ```bash
> $ free -h
> ```
> 
> **Creación del archivo:**
> ```bash
> $ dd if=/dev/zero of=archivo_grande.bin bs=1M count=100
> ```
> 
> **Después de crear el archivo:**
> ```bash
> $ free -h
> ```

#### Análisis del Comportamiento de la Memoria

Cuando se ejecuta el comando `dd`, se observa lo siguiente:

1. **Aumento del buff/cache**: El archivo creado es cacheado en memoria RAM para mejorar el rendimiento de futuras lecturas.

2. **Memoria disponible**: Aunque el valor de buff/cache aumenta, la memoria sigue considerándose "disponible" para aplicaciones.

3. **Optimización del kernel**: El kernel de Linux utiliza la memoria libre para cachear datos, maximizando la eficiencia del sistema sin comprometer la disponibilidad de memoria para procesos.

4. **Page Cache**: Los datos escritos permanecen en el page cache hasta que:
   - Otro proceso necesite esa memoria
   - El archivo sea modificado
   - El sistema necesite liberar memoria

Este comportamiento demuestra la gestión inteligente de memoria de Linux, donde "memoria libre" y "memoria en caché" son conceptos dinámicos y complementarios.

---

## RESUMEN DE EVALUACIÓN

### Tabla de Puntuación

| Tema | Sección | Puntos Asignados | Puntos Obtenidos |
|------|---------|------------------|------------------|
| **1. Gestión de Usuarios** | | **5** | **___** |
| | 1.1 Creación y administración | 2 | ___ |
| | 1.2 Permisos de acceso | 3 | ___ |
| **2. Gestión de Archivos** | | **5** | **___** |
| | 2.1 Manipulación de archivos | 2 | ___ |
| | 2.2 Búsqueda y compresión | 3 | ___ |
| **3. Gestión de Procesos** | | **5** | **___** |
| | 3.1 Monitoreo y control | 3 | ___ |
| | 3.2 Prioridades y CPU | 2 | ___ |
| **4. Gestión de Memoria** | | **5** | **___** |
| | 4.1 Visualización de memoria | 2 | ___ |
| | 4.2 Simulación de carga | 3 | ___ |
| **TOTAL** | | **20** | **___** |

---

## CONCLUSIONES GENERALES

Este informe documenta la realización de una evaluación práctica integral sobre los fundamentos de Sistemas Operativos, específicamente en entornos Linux. A través de las cuatro secciones principales, se han abordado competencias esenciales:

1. **Gestión de Usuarios**: Administración de usuarios, grupos y permisos.
2. **Gestión de Archivos**: Manipulación de directorios, archivos, búsqueda y compresión.
3. **Gestión de Procesos**: Monitoreo y control de procesos del sistema.
4. **Gestión de Memoria**: Análisis y comprensión del uso de memoria RAM.

Las secciones completadas demuestran comprensión de los conceptos fundamentales y aplicación práctica de comandos de administración del sistema operativo.

---

**Elaborado por:** [Nombre del Estudiante]  
**Fecha de elaboración:** 31 de octubre de 2025  
**Última actualización:** 31 de octubre de 2025

---

**FIN DEL DOCUMENTO**

