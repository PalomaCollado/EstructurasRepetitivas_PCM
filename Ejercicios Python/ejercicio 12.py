# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 12
# Enunciado: Determinar cuánto ahorrará una persona en un año
# si al final de cada mes deposita cantidades variables de dinero.
# Mostrar cuánto lleva ahorrado cada mes.

ahorro_total = 0

for mes in range(1, 13):

    cantidad = float(input("Introduce el dinero ahorrado en el mes " + str(mes) + ": "))

    ahorro_total = ahorro_total + cantidad

    print("Ahorro acumulado:", ahorro_total, "euros")

print("El ahorro total del año es:", ahorro_total, "euros")
