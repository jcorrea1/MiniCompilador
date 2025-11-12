class Nodo:
    pass


class Numero(Nodo):
    def __init__(self, valor):
        self.valor = float(valor)

    def __str__(self):
        return str(self.valor)


class Variable(Nodo):
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre


class OperacionBinaria(Nodo):
    def __init__(self, operador, izquierda, derecha):
        self.operador = operador
        self.izquierda = izquierda
        self.derecha = derecha

    def __str__(self):
        return f"({self.izquierda} {self.operador} {self.derecha})"


class Funcion(Nodo):
    def __init__(self, nombre, argumento):
        self.nombre = nombre
        self.argumento = argumento

    def __str__(self):
        return f"{self.nombre}({self.argumento})"


# 🔹 Imprimir AST de forma jerárquica
def imprimir_ast(nodo, prefijo="", es_ultimo=True):
    """Devuelve una representación en forma de árbol del AST"""
    if nodo is None:
        return ""

    if isinstance(nodo, Numero):
        texto = str(nodo.valor)
    elif isinstance(nodo, Variable):
        texto = nodo.nombre
    elif isinstance(nodo, Funcion):
        texto = f"{nodo.nombre}()"
    elif isinstance(nodo, OperacionBinaria):
        texto = nodo.operador
    else:
        texto = type(nodo).__name__

    linea = f"{prefijo}{'└── ' if es_ultimo else '├── '}{texto}\n"
    nuevo_prefijo = prefijo + ("    " if es_ultimo else "│   ")

    hijos = []
    if isinstance(nodo, OperacionBinaria):
        hijos = [nodo.izquierda, nodo.derecha]
    elif isinstance(nodo, Funcion):
        hijos = [nodo.argumento]

    for i, hijo in enumerate(hijos):
        linea += imprimir_ast(hijo, nuevo_prefijo, i == len(hijos) - 1)

    return linea
