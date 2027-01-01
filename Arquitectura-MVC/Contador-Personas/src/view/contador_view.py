
class Contador_view:
    
    def confirmar_otra_persona(self) -> bool:
        respuesta = input("¿Desea ingresar otra persona? (s/n): ").strip().lower()
        return respuesta == "s"

    def mostrar_reporte(
        self, total_personas: int, total_masculinos: int, total_femeninos: int
    ) -> None:
        print(f"Cantidad de personas: {total_personas}")
        print(f"Cantidad de hombres: {total_masculinos}")
        print(f"Cantidad de mujeres: {total_femeninos}")