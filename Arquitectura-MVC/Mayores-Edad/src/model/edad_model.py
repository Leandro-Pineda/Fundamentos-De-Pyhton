from src.model.persona_model import PersonaModel
class EdadModel:
    cnt_mayor_edad: int = 0
    cnt_menor_edad: int = 0
    cnt_total_persona: int = 0
    
    def __init__(self):
        self.cnt_mayor_edad = 0
        self.cnt_menor_edad = 0 
        self.cnt_total_persona = 0
    
    def procesar_persona(self, persona: PersonaModel):
        if persona.edad >= 18:
            self.cnt_mayor_edad += 1
        else:
            self.cnt_menor_edad += 1
        self.cnt_total_persona += 1    
    
    def reportar_mayores_edad(self) -> int:
        return self.cnt_mayor_edad
    
    def reportar_total_personas(self) -> int:
        return self.cnt_total_persona
    
    def reportar_porcentaje_mayores_edad(self) -> float:
        if self.cnt_total_persona == 0:
            return 0.0
        return (self.cnt_mayor_edad * 100) / self.cnt_total_persona
        