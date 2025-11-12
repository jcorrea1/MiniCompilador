from estructura_ast import Numero, Variable, OperacionBinaria, Funcion

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def token_actual(self):
        return self.tokens[self.pos] if self.pos < len(self.tokens) else ('EOF', None)

    def consumir(self, tipo=None):
        actual = self.token_actual()
        if tipo and actual[0] != tipo:
            raise SyntaxError(f"Se esperaba {tipo}, pero se encontró {actual}")
        self.pos += 1
        return actual

    def parse(self):
        return self.expresion()

    # + y -
    def expresion(self):
        nodo = self.termino()
        while self.token_actual()[0] in ('SUMA', 'RESTA'):
            operador = self.consumir()[1]
            derecha = self.termino()
            nodo = OperacionBinaria(operador, nodo, derecha)
        return nodo

    # * y /
    def termino(self):
        nodo = self.potencia()
        while self.token_actual()[0] in ('MULTIPLICACION', 'DIVISION'):
            operador = self.consumir()[1]
            derecha = self.potencia()
            nodo = OperacionBinaria(operador, nodo, derecha)
        return nodo

    # ^ (asociación derecha)
    def potencia(self):
        nodo = self.factor()
        if self.token_actual()[0] == 'POTENCIA':
            operador = self.consumir()[1]
            derecha = self.potencia()  # asociativo a la derecha
            nodo = OperacionBinaria(operador, nodo, derecha)
        return nodo

    # valores, variables, funciones, paréntesis, negativos
    def factor(self):
        token = self.token_actual()
        if token[0] == 'NUMERO':
            self.consumir('NUMERO')
            return Numero(token[1])
        elif token[0] == 'VARIABLE':
            self.consumir('VARIABLE')
            return Variable(token[1])
        elif token[0] == 'FUNCION':
            nombre = self.consumir('FUNCION')[1]
            self.consumir('PARENTESIS_IZQ')
            argumento = self.expresion()
            self.consumir('PARENTESIS_DER')
            return Funcion(nombre, argumento)
        elif token[0] == 'PARENTESIS_IZQ':
            self.consumir('PARENTESIS_IZQ')
            nodo = self.expresion()
            self.consumir('PARENTESIS_DER')
            return nodo
        elif token[0] == 'RESTA':
            self.consumir('RESTA')
            nodo = self.factor()
            return OperacionBinaria('-', Numero(0), nodo)
        else:
            actual = self.token_actual()
            raise SyntaxError(f"Token inesperado '{actual[1]}' en posición {self.pos} (tipo: {actual[0]})")
