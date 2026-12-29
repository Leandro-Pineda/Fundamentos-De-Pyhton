from edad import Edad
from persona import Persona

persona = Persona()

edad1 = Edad(15)
edad2 = Edad(14)
edad3 = Edad(19)
edad4 = Edad(20)
edad5 = Edad(16)
edad6 = Edad(18)

persona.procesar_edad(edad1)
persona.procesar_edad(edad2)
persona.procesar_edad(edad3)
persona.procesar_edad(edad4)
persona.procesar_edad(edad5)
persona.procesar_edad(edad6)

print(persona)