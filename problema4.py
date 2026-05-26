peliculas = [
    ["Alien", 1979, 8.5, "Ciencia Ficción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Shrek", 2001, 7.8, "Animación"],
    ["The Lord of the Rings: The Fellowship of the Ring", 2001, 8.8, "Fantasía"],
    ["Avatar", 2009, 7.8, "Ciencia Ficción"],
    ["Avengers: Endgame", 2019, 8.4, "Acción"],
    ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Forrest Gump", 1994, 8.8, "Drama"],
    ["The Ring", 2002, 8.8, "Terror"],
    ["The Lion King", 1994, 8.5, "Animación"],
    ["The Godfather", 1972, 9.2, "Crimen"],
    ["The Godfather: Part II", 1974, 9.0, "Crimen"],
    ["The Shawshank Redemption", 1994, 9.3, "Drama"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"],
    ["The Silence of the Lambs", 1991, 8.6, "Thriller"],
    ["The Green Mile", 1999, 8.6, "Drama"],
    ["The Prestige", 2006, 8.5, "Misterio"],
    ["The Departed", 2006, 8.5, "Crimen"],
    ["The Intouchables", 2011, 8.5, "Comedia"],
    ["The Hangover", 2009, 7.7, "Comedia"]
  
]
def mostrar_matriz():
    for pelicula in peliculas:
        try:
            print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            print("Fila inválida en la matriz de películas (se omite)")
def peliculas_por_año_y_calificacion(año_min, calificacion_min):
    resultado = []
    for pelicula in peliculas:
        try:
            if int(pelicula[1]) >= int(año_min) and float(pelicula[2]) >= float(calificacion_min):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    if not resultado:
        print("No se encontraron películas que cumplan los criterios.")
    return resultado
def menu():
    while True:
        print("\nMenú de opciones:")
        print("0. Mostrar matriz de películas")
        print("1. Buscar por año mínimo y calificación mínima")
        print("2. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "0":
            mostrar_matriz()
        elif opcion == "1":
            año = int(input("Ingrese el año mínimo: "))
            calificacion = float(input("Ingrese la calificación mínima: "))
            peliculas_por_año_y_calificacion(año, calificacion)
        elif opcion == "2":
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
