# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 1
# Enunciado: Crea una aplicación que pida un número y calcule su factorial.

numero = int(input("Introduce un número: "))

while numero < 0:
    print("El número debe ser positivo.")
    numero = int(input("Introduce un número: "))

factorial = 1

for i in range(1, numero + 1):
    factorial = factorial * i

print("El factorial es:", factorial)
