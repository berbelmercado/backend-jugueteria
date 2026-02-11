class Juguete:
    def __init__(self, nombre: str, precio: str, categoria: str):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def imprimir_datos(self) -> str:
        return (
            f"Nombre: {self.nombre}\nPrecio: {self.precio}\nCategoria: {self.categoria}"
        )


obj_juguete = Juguete("Muñeca", "15.99", "Muñecas")
print(obj_juguete.imprimir_datos())
