# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026

# Ejercicio 13
# Enunciado: Una empresa tiene el registro de las horas que trabaja
# diariamente un empleado durante seis días. Determinar el total
# de horas y el sueldo que recibirá por las horas trabajadas.

total_horas = 0

precio_hora = float(input("Introduce el sueldo por hora: "))

for dia in range(1, 7):

    horas = float(input("Introduce las horas trabajadas el día " + str(dia) + ": "))

    total_horas = total_horas + horas

sueldo = total_horas * precio_hora

print("Total de horas trabajadas:", total_horas)
print("Sueldo semanal:", sueldo, "euros")
