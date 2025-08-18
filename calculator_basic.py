# calculator_basic.py

import os

HISTORY_FILE = "historial.txt"
history = []

def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        for entry in history:
            f.write(entry + "\n")

def load_history():
    history.clear()
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            for line in f:
                history.append(line.rstrip("\n"))

def clear_history():
    history.clear()
    if os.path.exists(HISTORY_FILE):
        os.remove(HISTORY_FILE)

def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b

def calculator():
    load_history()
    while True:
        print("\n=== Calculadora ===")
        print("1) Sumar (+)")
        print("2) Restar (-)")
        print("3) Multiplicar (*)")
        print("4) Dividir (/)")
        print("5) Ver historial")
        print("6) Borrar historial")
        print("0) Salir")
        op = input("Opción: ").strip()

        if op == "0":
            save_history()
            print("¡Hasta luego!")
            break
        elif op == "5":
            print("\nHistorial:")
            if not history:
                print("(Vacío)")
            else:
                for entry in history:
                    print(entry)
            continue
        elif op == "6":
            clear_history()
            print("Historial borrado.")
            continue

        # Mapear entradas numéricas a operaciones
        symbol_map = {"1": "+", "2": "-", "3": "*", "4": "/"}
        op_symbol = symbol_map.get(op, op)  # permite también + - * /
        if op_symbol not in {"+", "-", "*", "/"}:
            print("Opción/operación no válida.")
            continue

        try:
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Entrada inválida. Deben ser números.")
            continue

        try:
            if op_symbol == "+": result = add(a, b)
            elif op_symbol == "-": result = subtract(a, b)
            elif op_symbol == "*": result = multiply(a, b)
            elif op_symbol == "/": result = divide(a, b)

            entry = f"{a} {op_symbol} {b} = {result}"
            history.append(entry)
            print(f"Resultado: {result}")
        except ZeroDivisionError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    calculator()
