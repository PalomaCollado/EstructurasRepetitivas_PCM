# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 9
# Enunciado: Dados dos números, uno real (base) y un entero
# positivo (exponente), calcular la potencia sin utilizar el operador
# de potencia.

base = float(input("Introduce la base: "))
exponente = int(input("Introduce el exponente: "))

while exponente < 0:
    print("El exponente debe ser positivo.")
    exponente = int(input("Introduce el exponente: "))

resultado = 1

for i in range(exponente):
    resultado = resultado * base

print("El resultado de la potencia es:", resultado)
