import re

TOKEN_REGEX = [
    ('ESPACIO', r'\s+'),
    ('NUMERO', r'\d+(\.\d+)?'),
    ('VARIABLE', r'[a-zA-Z_]\w*'),
    ('SUMA', r'\+'),
    ('RESTA', r'-'),
    ('MULTIPLICACION', r'\*'),
    ('DIVISION', r'/'),
    ('POTENCIA', r'\^'),
    ('PARENTESIS_IZQ', r'\('),
    ('PARENTESIS_DER', r'\)'),
]

FUNCIONES = {'sin', 'cos', 'tan', 'log', 'exp', 'sqrt'}

def lexer(expresion):
    tokens = []
    index = 0
    while index < len(expresion):
        match = None
        for tipo, patron in TOKEN_REGEX:
            regex = re.compile(patron)
            match = regex.match(expresion, index)
            if match:
                texto = match.group(0)
                if tipo != 'ESPACIO':
                    if tipo == 'VARIABLE' and texto in FUNCIONES:
                        tokens.append(('FUNCION', texto))
                    else:
                        tokens.append((tipo, texto))
                index = match.end()
                break
        if not match:
            raise SyntaxError(f"Token inválido en posición {index}: '{expresion[index]}'")

    # 🔹 Inserta multiplicación implícita (por ejemplo 4x → 4 * x o )x → ) * x)
    tokens_con_multiplicacion = []
    for i, token in enumerate(tokens):
        tokens_con_multiplicacion.append(token)
        if i < len(tokens) - 1:
            actual, siguiente = token, tokens[i + 1]
            # Casos como: NUMERO VARIABLE, VARIABLE NUMERO, VARIABLE ( , ) VARIABLE, NUMERO (
            if ((actual[0] in ('NUMERO', 'VARIABLE', 'PARENTESIS_DER')) and
                (siguiente[0] in ('VARIABLE', 'NUMERO', 'PARENTESIS_IZQ', 'FUNCION'))):
                tokens_con_multiplicacion.append(('MULTIPLICACION', '*'))

    return tokens_con_multiplicacion
