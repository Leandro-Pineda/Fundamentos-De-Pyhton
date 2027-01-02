class EdadView:
    def mostrar_mensaje(self, mensaje: str) -> None:
        print(mensaje)

    def confirmar_otra_persona(self) -> bool:
        respuesta = input("¿Desea ingresar otra persona? (s/n): ").strip().lower()
        return respuesta == "s"
    
    def reporte_general(
        self,
        cnt_mayor_edad: int,
        cnt_total_persona: int,
        porcentaje_mayores_edad: float,
    ) -> None:
        print(f"Cantidad de personas mayores de edad: {cnt_mayor_edad}")
        print(f"Cantidad total de personas: {cnt_total_persona}")
        print(f"Porcentaje de personas mayores de edad: {porcentaje_mayores_edad:.2f}%")