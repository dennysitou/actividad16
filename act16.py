class Libro:
    def __init__(self, titulo, autor, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_publicacion

    def mostrar_info(self):
        print(f"Titulo: {self.titulo} - Autor: {self.autor} - Año: {self.año_publicacion}")


lista_libros = []


def agregar_libro():
    try:
        titulo = input("Ingresar titulo del libro: ")
        autor = input("Ingresar autor del libro: ")
        año = int(input("Ingresar año de publicacion: "))
        libro = Libro(titulo, autor, año)
        lista_libros.append(libro)
        print("Libro agregado.\n")
    except ValueError:
        print("Error: El año de publicacion debe ser un numero entero.\n")


def mostrar_libros():
    if not lista_libros:
        print("No hay libros registrados.\n")
    else:
        print("\nLista de libros:")
        i = 1
        for libro in lista_libros:
            print(f"{i}. ", end="")
            libro.mostrar_info()
            i += 1
        print()


def eliminar_libro():
    titulo_buscado = input("Ingresar el título del libro a eliminar: ")
    encontrado = False
    for libro in lista_libros:
        if libro.titulo.lower() == titulo_buscado.lower():
            lista_libros.remove(libro)
            print("Libro eliminado.\n")
            encontrado = True
            break
    if not encontrado:
        print("Libro no encontrado.\n")


while True:
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Eliminar libro por titulo")
    print("4. Salir")

    try:
        opcion = int(input("Seleccionar una opcion: "))
        match opcion:
            case 1:
                agregar_libro()
            case 2:
                mostrar_libros()
            case 3:
                eliminar_libro()
            case 4:
                print("Fin del programa")
                break
            case _:
                print("Opción no valida.\n")
    except ValueError:
        print("Error: Debes ingresar un numero entero.\n")