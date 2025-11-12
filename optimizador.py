from estructura_ast import Numero, Variable, OperacionBinaria, Funcion
import math

class Optimizador:
    def simplificar(self, nodo):
        if isinstance(nodo, Numero) or isinstance(nodo, Variable):
            return nodo

        elif isinstance(nodo, Funcion):
            argumento = self.simplificar(nodo.argumento)
            if isinstance(argumento, Numero):
                valor = argumento.valor
                nombre = nodo.nombre
                try:
                    if nombre == 'sin':
                        return Numero(math.sin(valor))
                    elif nombre == 'cos':
                        return Numero(math.cos(valor))
                    elif nombre == 'tan':
                        return Numero(math.tan(valor))
                    elif nombre == 'log' and valor > 0:
                        return Numero(math.log(valor))
                    elif nombre == 'exp':
                        return Numero(math.exp(valor))
                    elif nombre == 'sqrt' and valor >= 0:
                        return Numero(math.sqrt(valor))
                except:
                    pass
            return Funcion(nodo.nombre, argumento)

        elif isinstance(nodo, OperacionBinaria):
            izquierda = self.simplificar(nodo.izquierda)
            derecha = self.simplificar(nodo.derecha)
            op = nodo.operador

            # Simplificación con constantes
            if isinstance(izquierda, Numero) and isinstance(derecha, Numero):
                if op == '+':
                    return Numero(izquierda.valor + derecha.valor)
                elif op == '-':
                    return Numero(izquierda.valor - derecha.valor)
                elif op == '*':
                    return Numero(izquierda.valor * derecha.valor)
                elif op == '/':
                    if derecha.valor != 0:
                        return Numero(izquierda.valor / derecha.valor)
                elif op == '^':
                    return Numero(izquierda.valor ** derecha.valor)

            # Reglas algebraicas básicas
            if op == '+':
                if isinstance(derecha, Numero) and derecha.valor == 0:
                    return izquierda
                if isinstance(izquierda, Numero) and izquierda.valor == 0:
                    return derecha

            elif op == '*':
                if isinstance(derecha, Numero):
                    if derecha.valor == 0:
                        return Numero(0)
                    elif derecha.valor == 1:
                        return izquierda
                if isinstance(izquierda, Numero):
                    if izquierda.valor == 0:
                        return Numero(0)
                    elif izquierda.valor == 1:
                        return derecha

            elif op == '-':
                if isinstance(derecha, Numero) and derecha.valor == 0:
                    return izquierda

            elif op == '/':
                if isinstance(derecha, Numero) and derecha.valor == 1:
                    return izquierda

            return OperacionBinaria(op, izquierda, derecha)

        else:
            return nodo