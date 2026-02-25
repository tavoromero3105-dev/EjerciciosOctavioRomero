import math
def leerValores():
  n=int(input("Profundidad del pozo(plug)="))
  u=int(input("Energia(plug/min)="))
  return n,u

def calcularTiempo(n,u):
  d = 1
  ascenso=0
  tiempo = 0
  while True:
    ascenso += u #desplazamiento hacia arriba
    tiempo += 1  #Tiempo de ascenso
    if ascenso >= n:  #Si llegó a la cima sale del ciclo
      break;
    ascenso -= d #Desplazamiento hacia abajo
    tiempo += 1  #Tiempo de descanso
  return tiempo

def mostrarResultados(timepo):
  print("Tiempo en salir:",tiempo)

n,u = leerValores()