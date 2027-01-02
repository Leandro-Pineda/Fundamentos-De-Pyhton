from src.model.edad_model import EdadModel
from src.controller.persona_controller import PersonaController
from src.view.edad_view import EdadView
from src.view.persona_view import PersonaView

class EdadController:
    def __init__(self, vista: EdadView, modelo: EdadModel):
        self.vista = vista
        self.modelo = modelo
        self.persona_controller = PersonaController(PersonaView())

    def procesar_persona(self) -> None:
        continuar = True
        while continuar:
            persona = self.persona_controller.cargar_persona()
            self.modelo.procesar_persona(persona)
            self.vista.mostrar_mensaje(persona.mayor_de_edad())
            continuar = self.vista.confirmar_otra_persona()

        self.vista.reporte_general(
            self.modelo.reportar_mayores_edad(),
            self.modelo.reportar_total_personas(),
            self.modelo.reportar_porcentaje_mayores_edad(),
        )