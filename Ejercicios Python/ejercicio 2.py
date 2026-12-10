# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026

# Ejercicio 2
#  Enunciado: Crea una aplicación que permita adivinar un número.
# La aplicación genera un número aleatorio del 1 al 100.
# Hay 10 intentos para acertarlo.

import random

numero_secreto = random.randint(1, 100)
intentos = 0
acertado = False

while intentos < 10 and acertado == False:

    numero = int(input("Adivina el número: "))
    intentos = intentos + 1

    if numero == numero_secreto:
        print("¡Has acertado!")
        print("Número de intentos:", intentos)
        acertado = True

    elif numero < numero_secreto:
        print("El número que buscas es mayor.")

    else:
        print("El número que buscas es menor.")

    if acertado == False:
        print("Intentos restantes:", 10 - intentos)

if acertado == False:
    print("Has agotado los intentos.")
    print("El número era:", numero_secreto)
