from src.model.persona_model import PersonaModel
from src.view.persona_view import PersonaView

class PersonaController:
    def __init__(self, vista: PersonaView):
        self.vista = vista
    
    def cargar_persona(self) -> PersonaModel:
        nombre = self.vista.ingresar_nombre()
        edad = self.vista.ingresar_edad()
        return PersonaModel(nombre, edad)
        