def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: No se puede dividir entre cero."

def potencia(a, b):
    return a ** b

def modulo(a, b):
    if b != 0:
        return a % b
    else:
        return "Error: No se puede dividir entre cero en el módulo."

def ejecutar_operacion(operacion, a, b):
    operaciones = {
        'suma': suma,
        'resta': resta,
        'multiplicacion': multiplicacion,
        'division': division,
        'potencia': potencia,
        'modulo': modulo
    }
    funcion = operaciones.get(operacion)
    if funcion:
        return funcion(a, b)
    else:
        return f"Operación '{operacion}' no válida."

def main():
    print("Calculadora completa (suma, resta, multiplicación, división, potencia y módulo)")
    try:
        num1 = float(input("Ingresa el primer número: "))
        num2 = float(input("Ingresa el segundo número: "))
    except ValueError:
        print("Por favor, ingresa solo números válidos.")
        return

    operacion = input("¿Qué operación deseas realizar? (suma, resta, multiplicacion, division, potencia, modulo): ").strip().lower()
    resultado = ejecutar_operacion(operacion, num1, num2)
    print(f"Resultado: {resultado}")

if __name__ == "__main__":
    main()