from estructura_ast import Numero, Variable, OperacionBinaria, Funcion

class AnalizadorSemantico:
    def __init__(self, contexto=None):
        self.contexto = contexto or {}

    def validar(self, nodo):
        if isinstance(nodo, Numero):
            return nodo.valor

        elif isinstance(nodo, Variable):
            if nodo.nombre not in self.contexto:
                raise ValueError(f"La variable '{nodo.nombre}' no tiene valor definido")
            return self.contexto[nodo.nombre]

        elif isinstance(nodo, OperacionBinaria):
            izquierda = self.validar(nodo.izquierda)
            derecha = self.validar(nodo.derecha)

            if nodo.operador == '/':
                if derecha == 0:
                    raise ZeroDivisionError("División por cero detectada")
            return 0  # No importa el valor, solo validamos

        elif isinstance(nodo, Funcion):
            argumento = self.validar(nodo.argumento)
            nombre = nodo.nombre

            if nombre == 'log' and argumento <= 0:
                raise ValueError(f"La función 'log' no está definida para x <= 0")
            elif nombre == 'sqrt' and argumento < 0:
                raise ValueError(f"La función 'sqrt' no está definida para x < 0")
            return 0

        else:
            raise TypeError(f"Tipo de nodo no reconocido: {type(nodo)}")