class PersonaModel:
    __nombre: str
    __edad: int
    
    def __init__(self, nombre: str, edad: int):
        self.__nombre = nombre
        self.__edad = edad
    
    @property
    def nombre(self) -> str:
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre: str):
        self.__nombre = nombre
        
    @property
    def edad(self) -> int:
        return self.__edad
    @edad.setter
    def edad(self, edad: int):
        self.__edad = edad  
        
    def mayor_de_edad(self)->str:
        if self.__edad >= 18:
            return f"{self.__nombre} es mayor de edad"
        else:
            return f"{self.__nombre} es menor de edad"            