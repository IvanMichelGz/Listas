class ArchivoG:
    def __init__(self):
        self.listaguardar = []

    def agregar_contenido(self):
        nombre = input("Nombre del archivo (sin .txt): ")
        texto = input("Escribe el texto que deseas agregar: ")

        with open(f"{nombre}.txt", "a", encoding="utf-8") as archivo:
            archivo.write(texto + "\n")

        self.listaguardar.append(nombre)
        print(f"Texto agregado a {nombre}.txt")


def main():
    while True:
        prueba = ArchivoG()
        prueba.agregar_contenido()
        n = int(input("¿Deseas detener la escritura? Escribe 1 para salir, otro número para continuar: "))
        if n == 1:
            break

main()