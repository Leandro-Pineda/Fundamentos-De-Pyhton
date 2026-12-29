class Edad:
    __edad: int
    
    def __init__(self, edad: int):
        self.__edad = edad
        
    @property
    def edad(self)-> int:
        return self.__edad
    
    @edad.setter
    def edad(self,edad: int):
        self.__edad = edad
    
    def edad_persona(self)-> int:
        return self.edad    
    