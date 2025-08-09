print("¿Cuántas horas trabajas?")
horas_trabajadas = int(input("> "))

print("¿Cuánto ganas por hora?")
ganancias_por_hora = int(input("> "))

ganancia_total = horas_trabajadas * ganancias_por_hora

print("Tu ganancia total es de: ")
print(ganancia_total)

print(f"Teniendo en cuenta tus horas trabajadas: {horas_trabajadas}, y tus ganancias por hora: {ganancias_por_hora}, tu ganacia total es de: {ganancia_total} ")

print("Eres millonario" if ganancias_por_hora >= 100 else "BRR BRR PATAPIN")