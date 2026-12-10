# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 7
# Enunciado: Mostrar la tabla de multiplicar de un número
# introducido por teclado.

numero = int(input("Introduce un número: "))

for i in range(1, 11):

    resultado = numero * i

    print(numero, "x", i, "=", resultado)
