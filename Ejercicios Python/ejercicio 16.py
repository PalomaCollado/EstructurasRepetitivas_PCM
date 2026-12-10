# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 16
# Enunciado: Una empresa paga a sus empleados según las horas
# trabajadas en la semana. Determinar el sueldo semanal de N
# trabajadores y cuánto pagó la empresa en total.

trabajadores = int(input("Introduce el número de trabajadores: "))
precio_hora = float(input("Introduce el precio por hora: "))

total_empresa = 0

for i in range(1, trabajadores + 1):

    horas = float(input("Introduce las horas trabajadas por el trabajador " + str(i) + ": "))

    sueldo = horas * precio_hora

    print("Sueldo del trabajador", i, ":", sueldo, "euros")

    total_empresa = total_empresa + sueldo

print("Total pagado por la empresa:", total_empresa, "euros")
