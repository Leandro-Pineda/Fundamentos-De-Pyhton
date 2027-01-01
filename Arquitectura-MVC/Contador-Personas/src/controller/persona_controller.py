from src.model.persona_model import Persona_model
from src.view.persona_view import Persona_view

class Persona_controller:
    def __init__(self, vista: Persona_view, modelo: Persona_model)->None:
        self.vista = vista
        self.modelo = modelo

    def cargar_persona(self)->Persona_model:
        self.modelo.nombre = self.vista.ingresar_nombre()
        self.modelo.sexo = self.vista.ingresar_sexo()
        return self.modelo
        