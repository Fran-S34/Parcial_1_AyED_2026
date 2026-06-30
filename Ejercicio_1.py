
superheroes = [
    "Iron Man",
    "Thor",
    "Hulk",
    "Black Widow",
    "Hawkeye",
    "Spider-Man",
    "Doctor Strange",
    "Black Panther",
    "Scarlet Witch",
    "Vision",
    "Falcon",
    "Winter Soldier",
    "Ant-Man",
    "Wasp",
    "Capitan America"
]


def buscar_capitan_america(lista, i=0):
    """Devuelve True si 'Capitan America' está en la lista de forma recursiva."""
    if i >= len(lista):
        return False
    if lista[i] == "Capitan America":
        return True
    return buscar_capitan_america(lista, i + 1)


def listar_superheroes(lista, i=0):
    """Imprime todos los superhéroes de la lista de forma recursiva."""
    if i >= len(lista):
        return
    print(lista[i])
    listar_superheroes(lista, i + 1)


if __name__ == "__main__":
    encontrado = buscar_capitan_america(superheroes)
    print("Capitan America está en la lista?")
    print("Respuesta: " , "Si" if encontrado else "No")
    print("\nListado completo de superhéroes:")
    listar_superheroes(superheroes)
