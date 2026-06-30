from super_heroes_data import superheroes

# Listado ordenado de manera ascendente por nombre de los personajes.

def ordenar_burbuja(personajes):
    """Ordena la lista de personajes por nombre en la misma lista."""
    n = len(personajes)

    for i in range(n):
        for j in range(0, n - i - 1):
            if personajes[j]["name"].lower() > personajes[j + 1]["name"].lower():
                personajes[j], personajes[j + 1] = (
                    personajes[j + 1],
                    personajes[j],
                )

def mostrar_personajes_ordenados_por_nombre(personajes):
    """Imprime el listado ordenado de personajes por nombre."""
    ordenar_burbuja(personajes)
    print("\nListado ordenado ascendentemente por nombre:")
    for personaje in personajes:
        print(personaje["name"])


# Determinar en que posicion esta The Thing y Rocket Raccoon.

def buscar_posicion(personajes, nombre):
    """Devuelve la posición de un personaje en la lista ordenada."""
    for i, personaje in enumerate(personajes):
        if personaje["name"].lower() == nombre.lower():
            return i
    return None

def mostrar_posiciones(personajes, nombres):
    """Imprime la posición de cada personaje buscado en la lista ordenada."""
    personajes_ordenados = personajes[:]
    ordenar_burbuja(personajes_ordenados)
    print("\nPosiciones buscadas:")
    for nombre in nombres:
        posicion = buscar_posicion(personajes_ordenados, nombre)
        if posicion is not None:
            print(f"{nombre}: posición {posicion}")
        else:
            print(f"{nombre}: no encontrado")

# Listar todos los villanos de la lista.

def mostrar_villanos(personajes):
    """Imprime los nombres de los villanos."""
    print("\nVillanos de la lista:")
    for personaje in personajes:
        if personaje.get("is_villain"):
            print(personaje["name"])

# Poner todos los villanos en una cola para determinar luego cuales aparecieron antes de 1980.

def crear_cola_villanos(personajes):
    """Construye una cola con todos los villanos."""
    return [personaje for personaje in personajes if personaje.get("is_villain")]

def mostrar_villanos_antes_de_1980(personajes):
    """Construye la cola de villanos y muestra los que aparecieron antes de 1980."""
    cola_villanos = crear_cola_villanos(personajes)
    villanos_anteriores = [villano for villano in cola_villanos if villano.get("first_appearance", 9999) < 1980]
    print("\nVillanos que aparecieron antes de 1980:")
    for villano in villanos_anteriores:
        print(f"{villano['name']} ({villano['first_appearance']})")

# Listar los superheores que comienzan con  Bl, G, My, y W.

def filtrar_personajes_por_prefijos(personajes, prefijos):
    """Devuelve los personajes cuyos nombres comienzan con alguno de los prefijos dados."""
    prefijos_minusculas = [pref.lower() for pref in prefijos]
    return [
        personaje
        for personaje in personajes
        if any(personaje["name"].lower().startswith(pref) for pref in prefijos_minusculas)
    ]

def mostrar_personajes_por_prefijos(personajes, prefijos):
    """Imprime los superhéroes que comienzan con los prefijos dados."""
    resultados = filtrar_personajes_por_prefijos(personajes, prefijos)
    print(f"\nSuperhéroes que comienzan con {', '.join(prefijos)}:")
    if not resultados:
        print("No se encontraron superhéroes con esos prefijos.")
        return
    for personaje in resultados:
        print(personaje["name"])

# Listado de personajes ordenado por nombre real de manera ascendente de los personajes.

def ordenar_burbuja_por_nombre_real(personajes):
    """Ordena la lista de personajes por nombre real en la misma lista."""
    n = len(personajes)

    for i in range(n):
        for j in range(0, n - i - 1):
            real_name_j = personajes[j].get("real_name", "") or ""
            real_name_j_1 = personajes[j + 1].get("real_name", "") or ""
            if real_name_j.lower() > real_name_j_1.lower():
                personajes[j], personajes[j + 1] = (
                    personajes[j + 1],
                    personajes[j],
                )

def mostrar_personajes_ordenados_por_nombre_real(personajes):
    """Imprime los personajes por nombre real de manera ascendente."""
    ordenar_burbuja_por_nombre_real(personajes)
    print("\nListado ordenado ascendentemente por nombre real:")
    for personaje in personajes:
        real_name = personaje.get('real_name', 'N/A') or 'N/A'
        print(f"{personaje['name']} - {real_name}")

#Listado de superheroes ordenados por fecha de aparación.

def ordenar_burbuja_por_fecha_aparicion(personajes):
    """Ordena la lista de personajes por fecha de aparición en la misma lista."""
    n = len(personajes)

    for i in range(n):
        for j in range(0, n - i - 1):
            if personajes[j].get("first_appearance", 9999) > personajes[j + 1].get("first_appearance", 9999):
                personajes[j], personajes[j + 1] = (
                    personajes[j + 1],
                    personajes[j],
                )

def mostrar_personajes_ordenados_por_fecha_aparicion(personajes):
    """Imprime los personajes por fecha de aparición."""
    ordenar_burbuja_por_fecha_aparicion(personajes)
    print("\nListado ordenado ascendentemente por fecha de aparición:")
    for personaje in personajes:
        print(f"{personaje['name']} - {personaje.get('first_appearance', 'N/A')}")

# Modificar el nombre real de Ant Man a Scott Lang.

def modificar_nombre_real_ant_man(personajes, nuevo_nombre="Scott Lang"):
    """Modifica el nombre real de Ant Man."""
    for personaje in personajes:
        if personaje["name"].lower() == "ant man":
            personaje["real_name"] = nuevo_nombre
            return True
    return False

# Mostrar los personajes que en su biografia incluyan la palabra time-traveling o suit.

def filtrar_personajes_por_biografia(personajes, palabras):
    """Devuelve los personajes cuya biografía contiene alguna de las palabras dadas."""
    palabras_minusculas = [palabra.lower() for palabra in palabras]
    return [
        personaje
        for personaje in personajes
        if any(palabra in personaje.get("short_bio", "").lower() for palabra in palabras_minusculas)
    ]


def mostrar_personajes_por_biografia(personajes, palabras):
    """Imprime los personajes cuya biografía incluye las palabras dadas."""
    resultados = filtrar_personajes_por_biografia(personajes, palabras)
    print(f"\nPersonajes cuya biografía contiene {', '.join(palabras)}:")
    if not resultados:
        print("No se encontraron personajes con esas palabras en la biografía.")
        return
    for personaje in resultados:
        print(personaje["name"])

# Eliminar a Electro y Baron Zemo de la lista y mostrar su información si estaba en la lista.

def eliminar_personajes_por_nombre(personajes, nombres):
    """Elimina los personajes con los nombres dados y devuelve los eliminados y restantes."""
    eliminados = []
    restantes = []
    nombres_minusculas = [nombre.lower() for nombre in nombres]

    for personaje in personajes:
        if personaje["name"].lower() in nombres_minusculas:
            eliminados.append(personaje)
        else:
            restantes.append(personaje)

    return eliminados, restantes

def mostrar_personajes_eliminados(personajes_eliminados):
    """Muestra la información de los personajes eliminados."""
    if personajes_eliminados:
        print("\nSe eliminaron los siguientes personajes:")
        for personaje in personajes_eliminados:
            print(
                f"{personaje['name']} - Alias: {personaje.get('alias', 'N/A')} - Nombre real: {personaje.get('real_name', 'N/A')} - "
                f"Apareció en: {personaje.get('first_appearance', 'N/A')} - Villano: {personaje.get('is_villain')}")
    else:
        print("\nNo se encontraron Electro ni Baron Zemo en la lista.")

def eliminar_y_mostrar_personajes(personajes, nombres):
    """Elimina y muestra los personajes eliminados."""
    eliminados, restantes = eliminar_personajes_por_nombre(personajes, nombres)
    mostrar_personajes_eliminados(eliminados)
    personajes[:] = restantes


if __name__ == "__main__":

    mostrar_personajes_ordenados_por_nombre(superheroes)

    mostrar_posiciones(superheroes, ["The Thing", "Rocket Raccoon"])

    mostrar_villanos(superheroes)

    mostrar_villanos_antes_de_1980(superheroes)

    mostrar_personajes_por_prefijos(superheroes, ["Bl", "G", "My", "W"])

    mostrar_personajes_ordenados_por_nombre_real(superheroes)

    mostrar_personajes_ordenados_por_fecha_aparicion(superheroes)

    modificar_nombre_real_ant_man(superheroes)

    mostrar_personajes_por_biografia(superheroes, ["time-traveling", "suit"])

    eliminar_y_mostrar_personajes(superheroes, ["Electro", "Baron Zemo"])
