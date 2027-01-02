class PersonaView:
    def ingresar_nombre(self) -> str:
        nombre = input("Ingrese el nombre de la persona: ")
        return nombre

    def ingresar_edad(self) -> int:
        edad = int(input("Ingrese la edad de la persona: "))
        return edad