from partido import Partido
class Equipo:
    cnt_ganado: int
    cnt_perdido: int
    
    def __init__(self):
        self.cnt_ganado = 0
        self.cnt_partido = 0
        
    def procesar_partido(self, partido: Partido):
        if partido.resultado_partido() == 1:
            self.cnt_ganado += 1
        self.cnt_partido += 1

    def porcentaje_ganado(self) -> float:
        if self.cnt_partido == 0:
            return 0.0
        return (self.cnt_ganado * 100 ) / self.cnt_partido
    def __str__(self) -> str:
        return (f"El porcentaje de partidos ganados es: {self.porcentaje_ganado():.2f}%")
