import os
import subprocess


# Función para leer y mostrar el contenido de un archivo Python
def mostrar_codigo(ruta_script):
    # Convertimos la ruta relativa en una ruta absoluta para evitar errores de ubicación
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        # Intentamos abrir el archivo en modo lectura ('r')
        with open(ruta_script_absoluta, 'r') as archivo:
            codigo = archivo.read()
            print(f"\n--- Visualizando Código: {ruta_script} ---\n")
            print(codigo)
            return codigo
    except FileNotFoundError:
        print("Error: El archivo no se encontró en la ruta especificada.")
        return None
    except Exception as e:
        print(f"Ocurrió un error inesperado al leer el archivo: {e}")
        return None


# Función para ejecutar el script seleccionado en una nueva ventana de terminal
def ejecutar_codigo(ruta_script):
    try:
        if os.name == 'nt':  # Verificamos si el sistema operativo es Windows
            # Ejecutamos el script usando 'cmd /k' para que la ventana no se cierre al terminar
            subprocess.Popen(['cmd', '/k', 'python', ruta_script])
        else:  # Para sistemas basados en Unix (Linux/macOS)
            subprocess.Popen(['xterm', '-hold', '-e', 'python3', ruta_script])
    except Exception as e:
        print(f"Error al intentar ejecutar el script: {e}")


# Función principal que gestiona el menú de navegación
def mostrar_menu():
    # Determinamos la ruta donde se está ejecutando este script
    ruta_base = os.path.dirname(__file__)

    # Diccionario que organiza las carpetas del proyecto.
    # ADAPTACIÓN: Aquí puedes añadir o cambiar los nombres según tus carpetas reales.
    unidades = {
        '1': 'Unidad 1',
        '2': 'Unidad 2'
        # Puedes añadir más como '3': 'Mis_Tareas'
    }

    while True:
        print("\n=========================================")
        print("     DASHBOARD DE GESTIÓN - POO")
        print("=========================================")

        # Recorremos el diccionario para mostrar las opciones disponibles
        for key in unidades:
            print(f"{key} - {unidades[key]}")
        print("0 - Salir del Dashboard")

        eleccion_unidad = input("\nSeleccione una unidad (o '0' para salir): ")

        if eleccion_unidad == '0':
            print("Cerrando el Dashboard. ¡Hasta luego!")
            break
        elif eleccion_unidad in unidades:
            # Construimos la ruta hacia la carpeta de la unidad elegida
            mostrar_sub_menu(os.path.join(ruta_base, unidades[eleccion_unidad]))
        else:
            print("Opción no válida. Intente nuevamente.")


# Función para navegar por las subcarpetas dentro de cada unidad
def mostrar_sub_menu(ruta_unidad):
    # Listamos solo los directorios (carpetas) dentro de la ruta indicada
    sub_carpetas = [f.name for f in os.scandir(ruta_unidad) if f.is_dir()]

    while True:
        print("\n--- Submenú: Selección de Carpeta ---")
        for i, carpeta in enumerate(sub_carpetas, start=1):
            print(f"{i} - {carpeta}")
        print("0 - Regresar al Menú Principal")

        eleccion_carpeta = input("\nSeleccione una carpeta: ")
        if eleccion_carpeta == '0':
            break
        else:
            try:
                # Validamos que la entrada sea un número y esté en el rango
                indice = int(eleccion_carpeta) - 1
                if 0 <= indice < len(sub_carpetas):
                    mostrar_scripts(os.path.join(ruta_unidad, sub_carpetas[indice]))
                else:
                    print("Número fuera de rango.")
            except ValueError:
                print("Por favor, ingrese un número válido.")


# Función final para elegir, ver y ejecutar archivos .py
def mostrar_scripts(ruta_sub_carpeta):
    # Filtramos para mostrar únicamente archivos que terminen en '.py'
    scripts = [f.name for f in os.scandir(ruta_sub_carpeta) if f.is_file() and f.name.endswith('.py')]

    while True:
        print("\n--- Scripts Disponibles ---")
        for i, script in enumerate(scripts, start=1):
            print(f"{i} - {script}")
        print("0 - Volver atrás")
        print("9 - Salir al Menú Principal")

        eleccion_script = input("\nSeleccione un script para gestionar: ")

        if eleccion_script == '0':
            break
        elif eleccion_script == '9':
            return
        else:
            try:
                indice = int(eleccion_script) - 1
                if 0 <= indice < len(scripts):
                    ruta_script = os.path.join(ruta_sub_carpeta, scripts[indice])
                    # Primero mostramos el código
                    if mostrar_codigo(ruta_script):
                        # Preguntamos si el usuario desea ejecutarlo
                        ejecutar = input("\n¿Desea ejecutar este script? (1: Sí, 0: No): ")
                        if ejecutar == '1':
                            ejecutar_codigo(ruta_script)
                        input("\nPresione Enter para continuar...")
                else:
                    print("Opción no válida.")
            except ValueError:
                print("Entrada no válida.")


# Punto de entrada del programa: solo se ejecuta si este archivo es el principal
if __name__ == "__main__":
    mostrar_menu()