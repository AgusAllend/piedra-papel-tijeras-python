nombre1 = input("¿Cómo se llamará el jugador 1?: ")
nombre2 = input("¿Cómo se llamará el jugador 2?: ")

while True: #Empieza el ciclo

    Jugador1 = input("¡Hola " + nombre1 + "! ¿Que eliges? ¿Piedra, Papel o Tijeras?: ").lower() #Agrega el nombre al mensaje y lo que el usuario ponga lo toma en lowercase
    Jugador2 = input("¡Hola " + nombre2 + "! ¿Que eliges? ¿Piedra, Papel o Tijeras?: ").lower()

    condicion1 = Jugador1 == "piedra" and Jugador2 == "tijeras"
    condicion2 = Jugador1 == "papel" and Jugador2 == "piedra"
    condicion3 = Jugador1 == "tijeras" and Jugador2 == "piedra"

    if Jugador1 == Jugador2:
        print("¡Ha sido un empate!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado: ", nombre1)
    else:
        print("Ha ganado: ", nombre2)
    
    seguir = input("Quieren seguir jugando? (si/no): ").lower() #Ahora pueden elegir seguir jugando mas turnos o no
    if seguir != "si":
        break #Si la respuesta es negativa el juego se corta