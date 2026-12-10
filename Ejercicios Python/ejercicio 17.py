# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 17
# Enunciado: Una empresa paga a sus empleados según las horas
# trabajadas en la semana. Se registran los días trabajados y las
# horas de cada día. Calcular el sueldo semanal de N trabajadores
# y el total pagado por la empresa.

trabajadores = int(input("Introduce el número de trabajadores: "))
precio_hora = float(input("Introduce el precio por hora: "))

total_empresa = 0

for i in range(1, trabajadores + 1):

    dias = int(input("Introduce los días trabajados por el empleado " + str(i) + ": "))

    total_horas = 0

    for dia in range(1, dias + 1):

        horas = float(input("Introduce las horas del día " + str(dia) + ": "))

        total_horas = total_horas + horas

    sueldo = total_horas * precio_hora

    print("Horas trabajadas:", total_horas)
    print("Sueldo semanal:", sueldo, "euros")

    total_empresa = total_empresa + sueldo

print("Total pagado por la empresa:", total_empresa, "euros")
