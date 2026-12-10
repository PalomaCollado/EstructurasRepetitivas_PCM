# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 20
# Enunciado: Mostrar en pantalla los N primeros números primos.
# Se pide por teclado la cantidad de números primos que queremos mostrar.

cantidad = int(input("¿Cuántos números primos quieres mostrar?: "))

numero = 2
contador = 0

while contador < cantidad:

    primo = True
    divisor = 2

    while divisor * divisor <= numero and primo == True:

        if numero % divisor == 0:
            primo = False

        divisor = divisor + 1

    if primo == True:

        print(numero)

        contador = contador + 1

    numero = numero + 1
