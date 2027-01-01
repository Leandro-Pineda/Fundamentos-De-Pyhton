class Persona_model:
    __nombre = str
    __sexo = str
    
    def __init__(self, nombre: str, sexo: str):
        self.__nombre = nombre
        self.__sexo = sexo
    
    @property
    def nombre(self)->str:
        return self.__nombre
    @nombre.setter
    def nombre(self, nombre:str):
        self.__nombre = nombre

    @property
    def sexo(self)->str:
        return self.__sexo

    @sexo.setter
    def sexo(self, sexo:str):
        self.__sexo = sexo
        
    def tipo_sexo(self)->str:
        sexo = self.sexo.strip().upper()
        if sexo == "M":
            return "Masculino"
        if sexo == "F":
            return "Femenino"    
        raise ValueError("El sexo debe ser 'M' o 'F'.")