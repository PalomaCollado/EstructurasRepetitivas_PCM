# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 10
# Enunciado: Mostrar las tablas de multiplicar de los números
# 1, 2, 3, 4 y 5.

for numero in range(1, 6):

    print("Tabla del", numero)

    for i in range(1, 11):

        resultado = numero * i

        print(numero, "x", i, "=", resultado)

    print("----------------")
