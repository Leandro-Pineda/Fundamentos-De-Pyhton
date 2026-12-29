from edad import Edad
class Persona:
    cnt_persona: int
    ac_edad: int
    
    def __init__(self):
        self.cnt_persona = 0
        self.ac_edad = 0
        
    def procesar_edad(self,edad: Edad)->None:
        self.cnt_persona += 1
        self.ac_edad += edad.edad_persona()
    
    def promedio_edad(self)-> int:
        if self.cnt_persona == 0:
            return 0
        return (self.ac_edad / self.cnt_persona)    
    
    def __str__(self)-> str:
        return (f"La edad promedio de las personas es: {self.promedio_edad()}")
        
            