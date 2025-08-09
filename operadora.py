print("Ingresa el primer número: ")
num1 = float(input("> "))

print("Ingresa un segundo número: ")
num2 = float(input("> "))

suma = num1 + num2

resta = num1 - num2

multipl = num1 * num2

if num2 != 0:
    divi = num1 /num2
    módulo = num1 % num2
else:
    divi = "Número indefinido"
    módulo = "Número indefinido"

potencia = num1 ** num2

print(f"""
      Suma: {suma}
      Resta: {resta}
      Multiplicación: {multipl}
      División: {divi}
      Potencia: {potencia}
      Módulo: {módulo}
      """)