class libro:
    def __init__(self, titulo, autor, paginas, disponible):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True
        """

        
        Args:
            titulo (str): Título del libro
            autor (str): Autor del libro
            paginas (int): Número total de páginas
        """
    
    def prestar(self):
        if self.disponible:
            self.disponible = False
            print("El libro a sido prestado")
        else: ("No esta disponible")

    
    def devolver(self):
        if self.disponible:
            self.disponible = True
            print("El libro a sido devuelto")
        else: ("El libro ya estaba en la biblioteca")

    
    def informacion(self):
        for x in libro:


# Prueba de la clase Libro
def main():
    # Crear dos objetos libro diferentes
    libro1 = ____("Don Quijote de la Mancha", "Miguel de Cervantes", 863)
    libro2 = ____("Cien años de soledad", "Gabriel García Márquez", 471)
    
    # Mostrar información inicial de los libros
    print("=== Información inicial de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())
    print("\n")
    
    # Prestar los libros
    print("=== Préstamo de libros ===")
    print(libro1.prestar())
    print(libro2.prestar())
    print("\n")
    
    # Intentar prestar un libro ya prestado
    print("=== Intento de préstamo de libros ya prestados ===")
    print(libro1.prestar())
    print("\n")
    
    # Mostrar información después del préstamo
    print("=== Información después del préstamo ===")
    print(libro1.informacion())
    print("\n")
    
    # Devolver un libro
    print("=== Devolución de libros ===")
    print(libro1.devolver())
    print("\n")
    
    # Intentar devolver un libro ya disponible
    print("=== Intento de devolución de libros ya disponibles ===")
    print(libro1.devolver())
    print("\n")
    
    # Mostrar información final
    print("=== Información final de los libros ===")
    print(libro1.informacion())
    print("\n")
    print(libro2.informacion())


if __name__ == "__main__":
    main()