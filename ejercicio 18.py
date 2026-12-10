# Nombre: Paloma Collado Mora
# Curso: 2º Bachillerato B
# Fecha: 07/12/2026

# Ejercicio 18
# Enunciado: Hacer un programa que muestre un cronómetro,
# indicando las horas, minutos y segundos.

import time

horas = 0
minutos = 0
segundos = 0

while True:

    print(horas, ":", minutos, ":", segundos)

    time.sleep(1)

    segundos = segundos + 1

    if segundos == 60:
        segundos = 0
        minutos = minutos + 1

    if minutos == 60:
        minutos = 0
        horas = horas + 1
