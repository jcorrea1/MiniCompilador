import math
from estructura_ast import Numero, Variable, OperacionBinaria, Funcion

class Evaluador:
    def __init__(self, contexto=None):
        # Diccionario con valores de variables: {'x': 2}
        self.contexto = contexto or {}

    def evaluar(self, nodo):
        if isinstance(nodo, Numero):
            return nodo.valor

        elif isinstance(nodo, Variable):
            if nodo.nombre in self.contexto:
                return self.contexto[nodo.nombre]
            else:
                raise ValueError(f"Variable '{nodo.nombre}' no definida en el contexto")

        elif isinstance(nodo, OperacionBinaria):
            izquierda = self.evaluar(nodo.izquierda)
            derecha = self.evaluar(nodo.derecha)
            op = nodo.operador

            if op == '+':
                return izquierda + derecha
            elif op == '-':
                return izquierda - derecha
            elif op == '*':
                return izquierda * derecha
            elif op == '/':
                return izquierda / derecha
            elif op == '^':
                return izquierda ** derecha
            else:
                raise ValueError(f"Operador desconocido: {op}")

        elif isinstance(nodo, Funcion):
            argumento = self.evaluar(nodo.argumento)
            nombre = nodo.nombre

            if nombre == 'sin':
                return math.sin(argumento)
            elif nombre == 'cos':
                return math.cos(argumento)
            elif nombre == 'tan':
                return math.tan(argumento)
            elif nombre == 'log':
                return math.log(argumento)
            elif nombre == 'exp':
                return math.exp(argumento)
            elif nombre == 'sqrt':
                return math.sqrt(argumento)
            else:
                raise ValueError(f"Función desconocida: {nombre}")

        else:
            raise TypeError(f"Tipo de nodo no reconocido: {type(nodo)}")