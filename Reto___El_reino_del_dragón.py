#Nombre: Felipe Marin Rocco 
#ID: 00609549
#Carrare: TI

import random
seguir = "si"


while seguir == "si":

    nombre = input("Ingrese su nombre: ")
    rutas = int(input("Cuantas rutas desea en su partida?: "))
    puntos = 0
    perdio = False

    for i in range (rutas):
        dragon = random.randint(1, 2)
        
        print("Que ruta desea seguir: (1 / 2)")
        ruta = int(input("Ruta seleccionada: "))

        if ruta == dragon:
            print("Fin del juego")
            print("Te encontraste con el Dragon Hambriento")
            perdio = True
            break
        else:
            print("Te encontraste con el Dragon Bondadoso: Obtuviste 100 puntos y una parte del tesoro del Dragon")
            puntos = puntos + 100

    if not perdio:
        print(f"Felicidades {nombre}, sobreviviste a todas las cuevas!")
        print(f"Obtuviste un total de {puntos} puntos")
   
    seguir = input("Desea jugar de nuevo? (si / no): ")