# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 4
# Enunciado: Pedir una cantidad de números e informar de cuántos
# son mayores que 0, menores que 0 e iguales a 0.

cantidad = int(input("¿Cuántos números vas a introducir?: "))

mayores = 0
menores = 0
iguales = 0

for i in range(cantidad):

    numero = float(input("Introduce un número: "))

    if numero > 0:
        mayores = mayores + 1

    elif numero < 0:
        menores = menores + 1

    else:
        iguales = iguales + 1

print("Mayores que 0:", mayores)
print("Menores que 0:", menores)
print("Iguales a 0:", iguales)
