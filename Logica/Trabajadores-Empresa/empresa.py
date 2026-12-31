from trabajador import Trabajador
class Empresa: 
    ac_monto_total: float
    
    def __init__(self)-> None:
        self.ac_monto_total = 0.00
    
    def procesar_trabajador(self, trabajador: Trabajador)-> None:
        self.ac_monto_total += trabajador.monto_total()
    
    def nomina_total(self)-> float:
        return self.ac_monto_total
    
    def __str__(self):
        return (f"La nomina total a pagar es: {self.nomina_total()}$")      