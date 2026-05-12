def saludar(nombre):
    return f"Hola, {nombre}! Bienvenida a tu mini proyecto en Python."


def main():
    nombre = input("Escribe tu nombre: ")
    mensaje = saludar(nombre)
    print(mensaje)


if __name__ == "__main__":
    main()