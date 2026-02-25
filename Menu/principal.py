from Ejercicios.ejercicio1 import ejercicio_1
from Ejercicios.ejercicio2 import ejercicio_2
from Ejercicios.ejercicio3 import ejercicio_3
from Ejercicios.ejercicio4 import ejercicio_4
 
from poo.clases.ejer1poo import ejercicio1
 
def menuPrincipal():
    while True:
        print("\n::Menú principal ::")
        print("1.- Ejercicio 1")
        print("2.- Ejercicio 2")
        print("3.- Ejercicio 3")
        print("4.- Ejercicio 4")
        print("5.- Salir")
       
        op = int(input("Ingrese la opcion deseada: "))
        print()
        match(op):
            case 1:
                #llamada a la funcion
                #ejercicio_1()
                
                #crear el objeto de la clase
                e1 = ejercicio1()
                #llamada los metodos
                e1.leerDatos()
                e1.calcularAprox()
                e1.mostrarResultados()
                
                ejercicio_1()
                print("\n")
            case 2:
                ejercicio_2()
                print("\n")
            case 3:
                ejercicio_3()
                print("\n")
            case 4:
                ejercicio_4()
                print("\n")
            case 5:
                print("Hasta pronto")
                break
            case _:
                print("ingrese un dato valido")
                print("\n")