# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026

# Ejercicio 15
# Enunciado: Una persona adquiere un producto para pagarlo en
# 20 meses. El primer mes paga 10 euros, el segundo 20 euros,
# el tercero 40 euros y así sucesivamente.
# Calcular el pago mensual y el total después de 20 meses.

pago = 10
total = 0

for mes in range(1, 21):

    print("Mes", mes, ":", pago, "euros")

    total = total + pago

    pago = pago * 2

print("Total pagado después de 20 meses:", total, "euros")
