#  Guía de Usuario: Dashboard de Gestión POO

Este documento explica el funcionamiento del script `Dashboard.py`, diseñado para organizar y ejecutar proyectos de **Programación Orientada a Objetos**.

##  Funcionamiento del Código
El script utiliza las librerías `os` y `subprocess` para navegar por el sistema de archivos y ejecutar procesos externos. Su estructura principal se divide en:

* **Lectura de Código (`mostrar_codigo`)**: Abre archivos `.py` en modo lectura y los imprime en la consola para su revisión.
* **Ejecución Externa (`ejecutar_codigo`)**: Detecta si estás en **Windows** (usando `cmd`) o **Unix** (usando `xterm`) para abrir una terminal independiente y correr el script seleccionado.
* **Navegación Dinámica**: Utiliza diccionarios y listas para explorar carpetas de forma jerárquica (Unidades > Subcarpetas > Scripts).

##  Instrucciones de Uso

### 1. Preparación de Carpetas
Para que el Dashboard funcione correctamente, tu proyecto debe tener la siguiente estructura:
* El archivo `Dashboard.py` en la raíz.
* Carpetas llamadas **"Unidad 1"** e **"Unidad 2"**.



### 2. Ejecución en PyCharm
1.  Abre el archivo `Dashboard.py`.
2.  Haz clic derecho en cualquier parte del editor de código.
3.  Selecciona **Run 'Dashboard'**.
4.  Se desplegará el **Menú Principal** en la consola inferior de PyCharm.

### 3. Navegación por Menús
* **Elegir Unidad**: Escribe `1` o `2` para entrar en las carpetas de la asignatura y presiona `Enter`.
* **Seleccionar Script**: El programa listará los archivos `.py` disponibles. Ingresa el número correspondiente al archivo que deseas abrir.
* **Acciones**:
    * El código fuente se mostrará automáticamente en pantalla para su lectura.
    * El programa preguntará: *¿Desea ejecutar el script?*. Presiona `1` para **Sí** o `0` para **No**.

