import math

class Estadistica:
    def __init__(self, datos):
        self.datos = datos
    
    def promedio(self):
        return sum(self.datos) / len(self.datos)
    
    def desviacion(self):
        n = len(self.datos)
        if n <= 1:
            return 0.0
        prom = self.promedio()
        suma_cuadrados = sum((x - prom) ** 2 for x in self.datos)
        varianza = suma_cuadrados / (n - 1)
        return math.sqrt(varianza)


def main():
    print("PROGRAMA ESTADÍSTICO - ORIENTADO A OBJETOS")
    print("==========================================")
    
    entrada = input("Ingrese 10 números separados por espacios: ").split()
    
    if len(entrada) != 10:
        print("Error: Debe ingresar exactamente 10 números")
        return
    
    try:
        datos = list(map(float, entrada))
        stats = Estadistica(datos)
        
        print(f"El promedio es {stats.promedio():.2f}")
        print(f"La desviación estándar es {stats.desviacion():.5f}")
        
    except ValueError:
        print("Error: Todos los valores deben ser números")


main()
