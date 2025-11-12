from estructura_ast import Numero, Variable, OperacionBinaria, Funcion


class GeneradorCodigo:
    def __init__(self, lenguaje='C'):
        self.lenguaje = lenguaje

    def generar(self, nodo):
        if isinstance(nodo, Numero):
            return str(float(nodo.valor))

        elif isinstance(nodo, Variable):
            return nodo.nombre

        elif isinstance(nodo, OperacionBinaria):
            izquierda = self.generar(nodo.izquierda)
            derecha = self.generar(nodo.derecha)
            op = nodo.operador

            if op == '^':
                return f"pow({izquierda}, {derecha})"
            return f"({izquierda} {op} {derecha})"

        elif isinstance(nodo, Funcion):
            argumento = self.generar(nodo.argumento)
            return f"{nodo.nombre}({argumento})"

        else:
            raise TypeError(f"Tipo de nodo no reconocido: {type(nodo)}")

    def generar_programa(self, nodo, variables):
        codigo = "#include <math.h>\n\n"
        codigo += "float calcular(" + ", ".join([f"float {v}" for v in variables]) + ") {\n"
        codigo += f"    return {self.generar(nodo)};\n"
        codigo += "}\n"
        return codigo
