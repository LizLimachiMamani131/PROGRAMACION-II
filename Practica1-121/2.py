class EcuacionCuadratica:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def getDiscriminante(self):
        return self.b * self.b - 4 * self.a * self.c
    
    def getRaiz1(self):
        d = self.getDiscriminante()
        if d < 0:
            return 0
        return (-self.b + (d ** 0.5)) / (2 * self.a)
    
    def getRaiz2(self):
        d = self.getDiscriminante()
        if d < 0:
            return 0
        return (-self.b - (d ** 0.5)) / (2 * self.a)
    
    def getRaizUnica(self):
        return -self.b / (2 * self.a)


def main():
    print("RESOLVEDOR DE ECUACIONES CUADRÁTICAS")
    
    valores = input("Ingrese a, b, c separados por espacios: ").split()
    
    if len(valores) != 3:
        print("Error: Debe ingresar exactamente 3 valores")
        return
    
    try:
        a, b, c = map(float, valores)
        ecuacion = EcuacionCuadratica(a, b, c)
        d = ecuacion.getDiscriminante()
        
        print(f"\nDiscriminante: {d}")
        
        if d > 0:
            print(f"La ecuación tiene dos raíces: {ecuacion.getRaiz1():.6f} y {ecuacion.getRaiz2():.6f}")
        elif d == 0:
            print(f"La ecuación tiene una raíz: {ecuacion.getRaizUnica():.1f}")
        else:
            print("La ecuación no tiene raíces reales")
            
    except ValueError:
        print("Error: Todos los valores deben ser números")
    except ZeroDivisionError:
        print("Error: El coeficiente 'a' no puede ser cero")


main()
