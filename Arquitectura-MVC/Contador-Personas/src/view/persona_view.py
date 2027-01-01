
class Persona_view:
    def ingresar_nombre(self) -> str:
        return input("Ingrese el nombre de la persona: ")

    def ingresar_sexo(self) -> str:
        while True:
            sexo = input("Ingrese el sexo de la persona (F/M): ").strip().upper()
            if sexo in ("F", "M"):
                return sexo
            print("Entrada no válida. Ingrese F o M.")
