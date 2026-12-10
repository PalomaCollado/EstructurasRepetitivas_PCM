# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 19
# Enunciado: Realizar un ejemplo de menú donde podamos escoger
# distintas opciones hasta seleccionar la opción de Salir.

opcion = 0

while opcion != 4:

    print("----- MENÚ -----")
    print("1. Sumar dos números")
    print("2. Restar dos números")
    print("3. Multiplicar dos números")
    print("4. Salir")

    opcion = int(input("Selecciona una opción: "))

    if opcion == 1:

        numero1 = float(input("Introduce el primer número: "))
        numero2 = float(input("Introduce el segundo número: "))

        resultado = numero1 + numero2

        print("Resultado:", resultado)

    elif opcion == 2:

        numero1 = float(input("Introduce el primer número: "))
        numero2 = float(input("Introduce el segundo número: "))

        resultado = numero1 - numero2

        print("Resultado:", resultado)

    elif opcion == 3:

        numero1 = float(input("Introduce el primer número: "))
        numero2 = float(input("Introduce el segundo número: "))

        resultado = numero1 * numero2

        print("Resultado:", resultado)

    elif opcion == 4:

        print("Has seleccionado salir.")

    else:

        print("Opción incorrecta.")

print("Programa terminado.")
