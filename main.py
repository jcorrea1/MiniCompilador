from lexer import lexer
from parser import Parser
from evaluador import Evaluador
from analizador_semantico import AnalizadorSemantico
from optimizador import Optimizador
from generador_codigo import GeneradorCodigo

def solicitar_contexto(variables):
    contexto = {}
    for var in variables:
        valor = float(input(f"Ingrese el valor de '{var}': "))
        contexto[var] = valor
    return contexto

def extraer_variables(tokens):
    return sorted(set(t[1] for t in tokens if t[0] == 'VARIABLE'))

if __name__ == "__main__":
    expresion = input("Ingrese una expresion algebraica: ")
    tokens = lexer(expresion)
    variables = extraer_variables(tokens)
    contexto = solicitar_contexto(variables)

    parser = Parser(tokens)
    ast = parser.parse()

    try:
        analizador = AnalizadorSemantico(contexto)
        analizador.validar(ast)

        optimizador = Optimizador()
        ast_simplificado = optimizador.simplificar(ast)

        evaluador = Evaluador(contexto)
        resultado = evaluador.evaluar(ast_simplificado)

        generador = GeneradorCodigo()
        codigo = generador.generar(ast_simplificado)

        print(f"\nResultado: {resultado}")
        print(f"Código generado: return {codigo};")

    except Exception as e:
        print(f"\n Error semántico: {e}")