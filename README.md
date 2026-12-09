# Lista de tareas CLI en Python

Herramienta de terminal para que los coordinadores operativos anoten, consulten y eliminen tareas pendientes, y las guarden en un archivo local para no perder seguimientos entre turnos.

Solo usa la librería estándar de Python (`csv`, `os`). No hay que instalar nada.

## Cómo usarla

```bash
python3 app.py     # abre el menú
python3 test.py    # ejecuta las pruebas
```

En Windows, si `python3` no funciona, usa `python app.py`.

Menú:

1. Agregar tarea (por título)
2. Ver tareas, con su posición numérica
3. Eliminar tarea, indicando su posición
4. Guardar en `todos.csv`
5. Cargar desde `todos.csv`
6. Salir (guarda antes de cerrar)

Al arrancar se cargan automáticamente las tareas de `todos.csv` si existe, así que al volver a abrir la terminal sigues donde lo dejaste.

## Funciones (`app.py`)

| Función | Qué hace |
| --- | --- |
| `add_one_task(title)` | Agrega una tarea al final de la lista en memoria |
| `print_list()` | Muestra las tareas con posiciones 1, 2, 3… |
| `delete_task(number_to_delete)` | Elimina por posición; si no existe, avisa y no cambia nada |
| `save_todos()` | Guarda las tareas en `todos.csv` (cabecera `title`, una tarea por fila) |
| `load_todos()` | Reconstruye la lista desde `todos.csv` |

Las tareas con comas, comillas o acentos se guardan y recuperan bien porque se usa el módulo `csv`.

## Fuera de alcance

Editar tareas en sitio: el flujo previsto es eliminar y volver a crear.
