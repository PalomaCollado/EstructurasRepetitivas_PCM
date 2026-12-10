# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026


# Ejercicio 5
# Enunciado: Pedir caracteres e imprimir VOCAL si son vocales
# y NO VOCAL en caso contrario. Termina al introducir un espacio.

caracter = input("Introduce un carácter (espacio para terminar): ")

while caracter != " ":

    if caracter.lower() in "aeiouáéíóúü" and len(caracter) == 1:
        print("VOCAL")
    else:
        print("NO VOCAL")

    caracter = input("Introduce otro carácter: ")

print("Programa terminado.")
