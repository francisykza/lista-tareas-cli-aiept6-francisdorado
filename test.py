"""Pruebas de la lista de tareas. Ejecuta: python3 test.py"""

import contextlib
import io
import os
import tempfile
import unittest

import app


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.original_file = app.TODOS_FILE
        app.TODOS_FILE = os.path.join(self.folder.name, "todos.csv")
        app.todos.clear()

    def tearDown(self):
        app.TODOS_FILE = self.original_file
        app.todos.clear()
        self.folder.cleanup()

    def run_quiet(self, function, *args):
        """Ejecuta una funcion sin ensuciar la salida y devuelve (resultado, texto)."""
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            result = function(*args)
        return result, buffer.getvalue()

    def test_add_one_task(self):
        self.run_quiet(app.add_one_task, "Revisar camiones")
        self.run_quiet(app.add_one_task, "Llamar al cliente")
        self.assertEqual(app.todos, ["Revisar camiones", "Llamar al cliente"])

    def test_add_empty_title_is_ignored(self):
        result, _ = self.run_quiet(app.add_one_task, "   ")
        self.assertFalse(result)
        self.assertEqual(app.todos, [])

    def test_print_list_numbers_start_at_one(self):
        app.todos[:] = ["A", "B"]
        _, text = self.run_quiet(app.print_list)
        self.assertIn("1. A", text)
        self.assertIn("2. B", text)

    def test_print_list_empty(self):
        _, text = self.run_quiet(app.print_list)
        self.assertIn("No hay tareas", text)

    def test_delete_task_removes_the_right_one(self):
        app.todos[:] = ["A", "B", "C"]
        self.run_quiet(app.delete_task, 2)
        self.assertEqual(app.todos, ["A", "C"])

    def test_delete_task_accepts_text_number(self):
        app.todos[:] = ["A", "B"]
        self.run_quiet(app.delete_task, "1")
        self.assertEqual(app.todos, ["B"])

    def test_delete_task_invalid_positions_change_nothing(self):
        app.todos[:] = ["A", "B"]
        for bad in (0, 3, -1, "x", None):
            result, _ = self.run_quiet(app.delete_task, bad)
            self.assertFalse(result)
        self.assertEqual(app.todos, ["A", "B"])

    def test_save_and_load_roundtrip(self):
        app.todos[:] = ["Una", "Con, coma", 'Con "comillas"', "Con ñ y acentó"]
        self.run_quiet(app.save_todos)
        app.todos.clear()
        self.run_quiet(app.load_todos)
        self.assertEqual(app.todos, ["Una", "Con, coma", 'Con "comillas"', "Con ñ y acentó"])

    def test_load_replaces_memory_and_keeps_same_list_object(self):
        same_list = app.todos
        app.todos[:] = ["X"]
        self.run_quiet(app.save_todos)
        app.todos[:] = ["Otra"]
        self.run_quiet(app.load_todos)
        self.assertIs(app.todos, same_list)
        self.assertEqual(app.todos, ["X"])

    def test_load_without_file_gives_empty_list(self):
        app.todos[:] = ["algo"]
        self.run_quiet(app.load_todos)
        self.assertEqual(app.todos, [])

    def test_many_tasks_in_one_run(self):
        for number in range(50):
            self.run_quiet(app.add_one_task, f"Tarea {number}")
        self.assertEqual(len(app.todos), 50)

    def test_full_flow(self):
        self.run_quiet(app.add_one_task, "A")
        self.run_quiet(app.add_one_task, "B")
        self.run_quiet(app.add_one_task, "C")
        self.run_quiet(app.delete_task, 1)
        self.run_quiet(app.save_todos)
        app.todos.clear()
        self.run_quiet(app.load_todos)
        self.assertEqual(app.todos, ["B", "C"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
