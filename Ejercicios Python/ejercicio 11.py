# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 11
# Enunciado: Escribir un programa que diga si un número
# introducido por teclado es o no primo.

numero = int(input("Introduce un número: "))

primo = True

if numero <= 1:
    primo = False

else:

    divisor = 2

    while divisor * divisor <= numero and primo == True:

        if numero % divisor == 0:
            primo = False

        divisor = divisor + 1

if primo == True:
    print("El número es primo.")
else:
    print("El número no es primo.")
