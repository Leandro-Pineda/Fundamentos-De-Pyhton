from src.model.persona_model import Persona_model
class Contador_model:
    cnt_masculino = int
    cnt_femenino = int
    cnt_persona = int
    
    def __init__(self)->None:
        self.cnt_masculino = 0
        self.cnt_femenino = 0
        self.cnt_persona = 0
        
    def procesar_persona(self, persona:Persona_model)->None:
        tipo_sexo = persona.tipo_sexo()
        if tipo_sexo == "Masculino":
            self.cnt_masculino += 1
        else:
            self.cnt_femenino += 1
        self.cnt_persona += 1
    
    def cantidad_personas(self)->int:
        return self.cnt_persona
    
    def cantidad_masculino(self)->int:
        return self.cnt_masculino
    
    def cantidad_femenino(self)->int:
        return self.cnt_femenino    