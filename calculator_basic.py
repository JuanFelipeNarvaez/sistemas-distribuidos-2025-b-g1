# calculator_basic.py

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

history = []

def calculator():
    while True:
        print("\nOperaciones disponibles: +, -, *, /, historial, salir")
        op = input("Elige una operación: ")

        if op == "salir":
            break
        elif op == "historial":
            print("\nHistorial:")
            for entry in history:
                print(entry)
            continue

        try:
            a = float(input("Ingresa el primer número: "))
            b = float(input("Ingresa el segundo número: "))
        except ValueError:
            print("Entrada inválida. Intenta de nuevo.")
            continue

        result = None
        if op == "+":
            result = add(a, b)
        elif op == "-":
            result = subtract(a, b)
        elif op == "*":
            result = multiply(a, b)
        elif op == "/":
            result = divide(a, b)
        else:
            print("Operación no válida.")
            continue

        history.append(f"{a} {op} {b} = {result}")
        print(f"Resultado: {result}")


if __name__ == "__main__":
    calculator()
