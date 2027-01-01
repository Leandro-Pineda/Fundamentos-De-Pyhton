from src.model.persona_model import Persona_model
from src.view.persona_view import Persona_view
from src.model.contador_model import Contador_model
from src.view.contador_view import Contador_view
from src.controller.persona_controller import Persona_controller

class Contador_controller:
    def __init__(self,vista: Contador_view, modelo: Contador_model)->None:
        self.vista = vista
        self.modelo = modelo
    
    def procesar_persona(self)->None:
        continuar = True
        while continuar:
            persona_model = Persona_model("", "")
            persona_view = Persona_view()
            persona_controller = Persona_controller(persona_view, persona_model)
            persona = persona_controller.cargar_persona()
            self.modelo.procesar_persona(persona)
            continuar = self.vista.confirmar_otra_persona()

        self.vista.mostrar_reporte(
            self.modelo.cantidad_personas(),
            self.modelo.cantidad_masculino(),
            self.modelo.cantidad_femenino()
        )