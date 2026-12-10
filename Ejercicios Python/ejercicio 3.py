# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026

# Ejercicio 3
# Enunciado: Pedir números hasta introducir un cero.
# Imprimir la suma y la media de todos los números introducidos.



suma = 0
contador = 0

suma = 0
contador = 0

while True:
    num = int(input("Introduce un número (debe terminar en 0 para parar): "))

    if num % 10 != 0:
        print("Error: el número no termina en 0.")
        suma += num
        contador += 1
    else:
        print("¡Correcto! Número terminado en 0 detectado. Fin del programa.")
        break

if contador > 0:
    media = suma / contador
    print(f"Suma de los números anteriores: {suma}")
    print(f"Media: {media:.2f}")
else:
    print("No introdujiste ningún número previo.")
