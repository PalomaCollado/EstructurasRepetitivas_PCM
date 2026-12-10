# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026
# Ejercicio 8
# Enunciado: Pedir los límites inferior y superior de un intervalo.
# Introducir números hasta introducir un 0.
# Calcular la suma de los números dentro del intervalo abierto,
# cuántos están fuera y si se ha introducido algún límite.

inferior = float(input("Introduce el límite inferior: "))
superior = float(input("Introduce el límite superior: "))

while inferior >= superior:
    print("El límite inferior debe ser menor que el superior.")
    inferior = float(input("Introduce el límite inferior: "))
    superior = float(input("Introduce el límite superior: "))

suma = 0
fuera = 0
limites = False

numero = float(input("Introduce un número (0 para terminar): "))

while numero != 0:

    if numero > inferior and numero < superior:
        suma = suma + numero

    elif numero < inferior or numero > superior:
        fuera = fuera + 1

    else:
        limites = True

    numero = float(input("Introduce otro número (0 para terminar): "))

    print("La suma dentro del intervalo es:", suma)
    print("Números fuera del intervalo:", fuera)

    if limites:
        print("Se ha introducido algún número igual a los límites.")
    else:
        print("No se ha introducido ningún número igual a los límites.")

