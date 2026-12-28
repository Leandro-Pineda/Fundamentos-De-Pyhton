from partido import Partido
from equipo import Equipo

equipo = Equipo()

part1 = Partido(1)
part2 = Partido(1)
part3 = Partido(0)
part4 = Partido(1)
part5 = Partido(0)
part6 = Partido(1)
part7 = Partido(1)

equipo.procesar_partido(part1)
equipo.procesar_partido(part2)
equipo.procesar_partido(part3)
equipo.procesar_partido(part4)
equipo.procesar_partido(part5)
equipo.procesar_partido(part6)
equipo.procesar_partido(part7)

print(equipo)

