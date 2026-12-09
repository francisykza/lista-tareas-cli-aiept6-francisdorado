"""Lista de tareas CLI.

Solo usa la libreria estandar de Python (csv, os).
Las tareas viven en memoria, en la lista `todos`, y se guardan en `todos.csv`.
"""

import csv
import os

TODOS_FILE = "todos.csv"
HEADER = ["title"]

# Lista de tareas pendientes (en memoria). Se modifica siempre "en su sitio"
# para que cualquier modulo que la importe vea los cambios.
todos = []


def add_one_task(title):
    """Agrega una nueva tarea al final de la lista en memoria."""
    title = str(title).strip()
    if not title:
        print("La tarea no puede estar vacia.")
        return False
    todos.append(title)
    print(f"Tarea agregada: {title}")
    return True


def print_list():
    """Muestra todas las tareas con su posicion numerica (empieza en 1)."""
    if not todos:
        print("No hay tareas pendientes.")
        return
    print("Tareas pendientes:")
    for position, title in enumerate(todos, start=1):
        print(f"  {position}. {title}")


def delete_task(number_to_delete):
    """Elimina la tarea que esta en la posicion indicada (empieza en 1)."""
    try:
        position = int(number_to_delete)
    except (TypeError, ValueError):
        print("Escribe el numero de la tarea que quieres eliminar.")
        return False
    if position < 1 or position > len(todos):
        print(f"No existe la tarea {position}. Hay {len(todos)} tarea(s).")
        return False
    removed = todos.pop(position - 1)
    print(f"Tarea eliminada: {removed}")
    return True


def save_todos():
    """Guarda las tareas actuales en todos.csv (una tarea por fila)."""
    with open(TODOS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(HEADER)
        for title in todos:
            writer.writerow([title])
    print(f"{len(todos)} tarea(s) guardadas en {TODOS_FILE}.")


def load_todos():
    """Carga las tareas desde todos.csv y sustituye la lista en memoria."""
    if not os.path.exists(TODOS_FILE):
        print(f"Todavia no existe {TODOS_FILE}. Empiezas con la lista vacia.")
        todos.clear()
        return
    with open(TODOS_FILE, newline="", encoding="utf-8") as file:
        rows = list(csv.reader(file))
    loaded = [row[0] for row in rows[1:] if row and row[0].strip()]
    todos[:] = loaded
    print(f"{len(todos)} tarea(s) cargadas desde {TODOS_FILE}.")


MENU = """
=== Lista de tareas ===
1. Agregar tarea
2. Ver tareas
3. Eliminar tarea
4. Guardar en todos.csv
5. Cargar desde todos.csv
6. Salir (guarda antes de cerrar)
"""


def main():
    load_todos()
    while True:
        print(MENU)
        try:
            option = input("Elige una opcion (1-6): ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            option = "6"

        if option == "1":
            add_one_task(input("Titulo de la tarea: "))
        elif option == "2":
            print_list()
        elif option == "3":
            print_list()
            if todos:
                delete_task(input("Numero de la tarea a eliminar: "))
        elif option == "4":
            save_todos()
        elif option == "5":
            load_todos()
        elif option == "6":
            save_todos()
            print("Hasta pronto.")
            break
        else:
            print("Opcion no valida. Elige un numero del 1 al 6.")


if __name__ == "__main__":
    main()
