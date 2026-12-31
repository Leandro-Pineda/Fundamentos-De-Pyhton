from trabajador import Trabajador
from empresa import Empresa

empresa = Empresa()

trab1 = Trabajador("Mary",30,10)
trab2 = Trabajador("Jose",35,5)
trab3 = Trabajador("Carlos",35,0)
trab4 = Trabajador("Pedro",25,10)

empresa.procesar_trabajador(trab1)
empresa.procesar_trabajador(trab2)
empresa.procesar_trabajador(trab3)
empresa.procesar_trabajador(trab4)

print(f"{trab1}\n {trab2}\n {trab3}\n {trab4}")
print(empresa)
