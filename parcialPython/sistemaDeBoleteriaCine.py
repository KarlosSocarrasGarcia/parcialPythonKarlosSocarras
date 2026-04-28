peliculas = ("Avengers Doomsday", "Supergirl", "Mario Bros Galaxy", "Toy Story 5")

horarios = ("12:00M", "2:00PM", "5:00PM", "8:00PM", "11:00PM")

salas = {
    "2D": 12000,
    "2D VIP": 18000,
    "3D": 21000,
    "3D VIP": 24500,
    "4D": 32000,
    "4D VIP": 36000,
    "4D MAX": 45000
}

ventas = []

def consultarcine():
    while True:
        print("Bienvenido al Cine Más Sabrosón de Todo Colombia")
        accion = input("¿Quieres consultar precios de películas o ver horarios? \n Si quiere consultar precios, marque 1, si quiere solo ver horarios, marque 2, si desea salir, marque 3: ").lower()
        if accion == "3":
            print("Saliendo del programa, esperamos verlo pronto...")
            break
        elif accion == "2":
            for nombrepelicula in peliculas:
                print("Pelicula: " + nombrepelicula)
                print("Horarios: " + str(horarios))
        elif accion == "1":
            try:
                peliculadigitada = input("¿Que pelicula desea ver?: ").lower().strip()
                peliculaencontrada = False
                peliculafinal = ""
                for peliculaindividual in peliculas:
                    if peliculaindividual.lower() == peliculadigitada:
                        peliculaencontrada = True
                        peliculafinal = peliculaindividual
                        break
                if peliculaencontrada == True:
                    print("Pelicula seleccionada: " + peliculafinal)
                    print("Horarios disponibles: " + str(horarios))
                    print("Salas disponibles: 2D, 2D VIP, 3D, 3D VIP, 4D, 4D VIP, 4D MAX")
                    salaescogida = input("Escriba el tipo de sala: ").upper().strip()
                    preciounidad = salas[salaescogida]
                    cantidad = int(input("¿Cuantas boletas desea comprar?: "))
                    if cantidad > 0:
                        totalcompra = preciounidad * cantidad
                        print("Compra exitosa")
                        print("Pelicula: " + peliculafinal)
                        print("Sala: " + salaescogida)
                        print("Total a pagar: " + str(totalcompra))
                        ventas.append(totalcompra)
                    else:
                        print("La cantidad debe ser un numero positivo")
                else:
                    print("Error: La pelicula no existe en nuestra base de datos")
            except KeyError:
                print("Esa sala no existe, verifique los nombres disponibles")
            except ValueError:
                print("Debe ingresar un numero entero para la cantidad")
            except:
                print("Ocurrio un error inesperado")
consultarcine()