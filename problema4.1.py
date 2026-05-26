
import json
import os
import shutil
import time

JSON_PATH = os.path.join(os.path.dirname(__file__), 'peliculas.json')

default_peliculas = [
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["The Dark Knight", 2008, 9.0, "Acción"],
    ["Interstellar", 2014, 8.6, "Ciencia Ficción"],
    ["Pulp Fiction", 1994, 8.9, "Crimen"],
    ["The Shawshank Redemption", 1994, 9.3, "Drama"],
    ["Avatar", 2009, 7.8, "Ciencia Ficción"],
    ["Avengers: Endgame", 2019, 8.4, "Acción"],
    ["The Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Forrest Gump", 1994, 8.8, "Drama"]
]

def cargar_peliculas():
    def validar_pelicula(item):
        if not isinstance(item, (list, tuple)):
            return None
        if len(item) < 4:
            return None
        titulo, año, calificacion, genero = item[0], item[1], item[2], item[3]
        if not isinstance(titulo, str) or not titulo.strip():
            return None
        try:
            año = int(año)
        except Exception:
            return None
        try:
            calificacion = float(calificacion)
        except Exception:
            return None
        if not isinstance(genero, str) or not genero.strip():
            return None
        # normalizar valores básicos
        return [titulo.strip(), año, calificacion, genero.strip()]

    if os.path.exists(JSON_PATH):
        try:
            with open(JSON_PATH, 'r', encoding='utf-8') as f:
                data = json.load(f)
            if isinstance(data, list):
                peliculas_limpias = []
                for idx, item in enumerate(data):
                    limpio = validar_pelicula(item)
                    if limpio is not None:
                        peliculas_limpias.append(limpio)
                    else:
                        print(f"Aviso: fila {idx+1} en {JSON_PATH} ignorada (formato inválido)")
                if peliculas_limpias:
                    return peliculas_limpias
                # Si no quedó ninguna película válida, se sigue a default
        except Exception as e:
            # Hacer backup del archivo corrupto para que el usuario pueda revisarlo
            try:
                stamp = time.strftime('%Y%m%d_%H%M%S')
                bak = JSON_PATH + f'.bak_{stamp}'
                shutil.copy2(JSON_PATH, bak)
                print(f"Archivo JSON inválido. Se creó un backup en: {bak}")
            except Exception:
                print(f"Error leyendo {JSON_PATH}: {e}")
    return default_peliculas.copy()

import unicodedata

def normalizar_texto(texto):
    if not isinstance(texto, str):
        return ''
    texto = unicodedata.normalize('NFKD', texto)
    texto = ''.join(c for c in texto if not unicodedata.combining(c))
    return texto.lower().strip()

def guardar_peliculas():
    try:
        with open(JSON_PATH, 'w', encoding='utf-8') as f:
            json.dump(peliculas, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error guardando archivo: {e}")

peliculas = cargar_peliculas()
def peliculas_por_genero(genero, match_all=False):
    if isinstance(genero, str):
        generos = [normalizar_texto(g) for g in genero.split(',') if g.strip()]
    else:
        try:
            generos = [normalizar_texto(g) for g in genero]
        except Exception:
            generos = []

    if not generos:
        print("No se indicó un género válido.")
        return []

    resultado = []
    for pelicula in peliculas:
        try:
            campo = normalizar_texto(pelicula[3])
        except Exception:
            continue
        if match_all:
            if all(term in campo for term in generos):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        else:
            if any(term in campo for term in generos):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
    if not resultado:
        print("No se encontraron películas para esos géneros.")
    return resultado
def peliculas_por_año(año):
    resultado = []
    for pelicula in peliculas:
        try:
            if int(pelicula[1]) >= int(año):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    return resultado
def peliculas_por_calificacion(calificacion):
    resultado = []
    for pelicula in peliculas:
        try:
            if float(pelicula[2]) >= float(calificacion):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    return resultado
def peliculas_populares():
    resultado = []
    for pelicula in peliculas:
        try:
            if float(pelicula[2]) >= 7.5:
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    return resultado
def buscar_pelicula(matriz, titulo, año=None, calificacion=None, genero=None):
    resultados = []
    termino = normalizar_texto(titulo)
    for pelicula in matriz:
        try:
            if termino not in normalizar_texto(pelicula[0]):
                continue
            if año is not None and int(pelicula[1]) != int(año):
                continue
            if calificacion is not None and float(pelicula[2]) < float(calificacion):
                continue
            if genero is not None and normalizar_texto(genero) not in normalizar_texto(pelicula[3]):
                continue
            resultados.append(pelicula)
            print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    if not resultados:
        print("Película no encontrada.")
    return resultados

def mostrar_matriz():
    for pelicula in peliculas:
        try:
            print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            print("Fila inválida en la matriz de películas (se omite)")

def peliculas_recientes(desde=2015):
    resultado = []
    for pelicula in peliculas:
        try:
            if int(pelicula[1]) >= int(desde):
                resultado.append(pelicula)
                print(f"Título: {pelicula[0]} | Año: {pelicula[1]} | Calificación: {pelicula[2]} | Género: {pelicula[3]}")
        except Exception:
            continue
    return resultado

def agregar_pelicula():
    # Validar título
    while True:
        titulo = input("Ingrese el título: ").strip()
        if titulo:
            break
        print("Título vacío. Intente nuevamente.")
    # Validar año
    while True:
        año_str = input("Ingrese el año: ").strip()
        try:
            año = int(año_str)
            break
        except Exception:
            print("Año inválido. Ingrese un número entero.")
    # Validar calificación
    while True:
        cal_str = input("Ingrese la calificación (0-10): ").strip()
        try:
            calificacion = float(cal_str)
            if 0 <= calificacion <= 10:
                break
            else:
                print("La calificación debe estar entre 0 y 10.")
        except Exception:
            print("Calificación inválida. Ingrese un número (por ejemplo 7.5).")
    # Validar género
    while True:
        genero = input("Ingrese el género: ").strip()
        if genero:
            break
        print("Género vacío. Intente nuevamente.")
    peliculas.append([titulo, año, calificacion, genero])
    print("Película agregada correctamente.")
    guardar_peliculas()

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
# Menu de opciones
def menu():
    while True:
        print("\nMenú de opciones:")
        print("0. Mostrar matriz de películas")
        print("1. Buscar películas por género")
        print("2. Buscar películas por año")
        print("3. Buscar películas por calificación")
        print("4. Mostrar películas populares")
        print("5. Buscar películas recientes")
        print("6. Buscar película por título")
        print("7. Buscar por año mínimo y calificación mínima")
        print("8. Agregar película")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "0":
            mostrar_matriz()
        elif opcion == "1":
            genero = input("Ingrese uno o varios géneros (separados por comas): ")
            peliculas_por_genero(genero)
        elif opcion == "2":
            año = int(input("Ingrese el año mínimo: "))
            peliculas_por_año(año)
        elif opcion == "3":
            calificacion = float(input("Ingrese la calificación mínima: "))
            peliculas_por_calificacion(calificacion)
        elif opcion == "4":
            peliculas_populares()
        elif opcion == "5":
            peliculas_recientes()
        elif opcion == "6":
            titulo = input("Ingrese el título de la película: ")
            buscar_pelicula(peliculas, titulo)
        elif opcion == "7":
            año = int(input("Ingrese el año mínimo: "))
            calificacion = float(input("Ingrese la calificación mínima: "))
            peliculas_por_año_y_calificacion(año, calificacion)
        elif opcion == "8":
            agregar_pelicula()
        elif opcion == "9":
            guardar_peliculas()
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu()