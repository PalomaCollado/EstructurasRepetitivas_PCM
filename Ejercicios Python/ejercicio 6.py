# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 6
# Enunciado: Escribir un programa que imprima todos los números
# pares entre dos números que se le pidan al usuario.

numero1 = int(input("Introduce el primer número: "))
numero2 = int(input("Introduce el segundo número: "))

if numero1 > numero2:
    auxiliar = numero1
    numero1 = numero2
    numero2 = auxiliar

for i in range(numero1, numero2 + 1):

    if i % 2 == 0:
        print(i)
