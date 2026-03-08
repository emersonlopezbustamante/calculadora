print("CALCULADORA BÁSICA")

num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))

print("Operaciones disponibles:")
print("+ Sumar")
print("- Restar")
print("* Multiplicar")
print("/ Dividir")

op = input("Elige una opción (1/2/3/4): ")

if op == "+":
    resultado = num1 + num2
    print("Resultado:", resultado)

elif op == "-":
    resultado = num1 - num2
    print("Resultado:", resultado)

elif op == "*":
    resultado = num1 * num2
    print("Resultado:", resultado)

elif op == "/":
    if num2 != 0:
        resultado = num1 / num2
        print("Resultado:", resultado)
    else:
        print("Error: no se puede dividir entre 0")

else:
    print("Opción no válida")
