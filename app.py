from flask import Flask, render_template, request
from lexer import lexer
from parser import Parser
from evaluador import Evaluador
from optimizador import Optimizador
from validador import validar_contexto
from estructura_ast import imprimir_ast
from generador_codigo import GeneradorCodigo

app = Flask(__name__)

# ===========================================================
# FUNCIÓN DE EXPLICACIÓN PASO A PASO
# ===========================================================
def construir_explicacion(tokens, ast, contexto, ast_simplificado, resultado, codigo_c):
    """Genera una explicación didáctica paso a paso para el usuario (en 7 pasos principales)."""
    pasos_exp = []

    # 1 Tokenización - Formatear tokens de manera más legible
    tokens_formateados = []
    for token_type, token_value in tokens:
        tokens_formateados.append(f"{token_type} = '{token_value}'")
    
    tokens_str = ",<br>".join(tokens_formateados)

    paso1 = (
        "<div class='paso'>"
        "<h3>Paso 1: Tokenización</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Qué encontró el analizador léxico:</strong></p>"
        "<div class='codigo'>" + tokens_str + "</div>"
        "<p><strong>Explicación:</strong> El lexer separó la expresión en números, variables y operadores. "
        "También detecta multiplicaciones implícitas (por ejemplo '4x' → '4 * x').</p>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso1)

    # 2 Parsing / AST
    paso2 = (
        "<div class='paso'>"
        "<h3>Paso 2: Análisis sintáctico (Parsing)</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Cómo se construyó el AST:</strong></p>"
        "<p><strong>Árbol de sintaxis (AST):</strong></p>"
        "<pre class='ast'>" + imprimir_ast(ast) + "</pre>"
        "<p><strong>Explicación:</strong> El parser construyó el árbol de acuerdo con la precedencia de operadores "
        "(potencia > multiplicación/división > suma/resta). La potencia es asociativa a la derecha.</p>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso2)

    # 3 Contexto / valores
    if contexto:
        paso3 = (
            "<div class='paso'>"
            "<h3>Paso 3: Contexto</h3>"
            "<div class='contenido-paso'>"
            "<p><strong>Valores asignados a las variables:</strong></p>"
            "<div class='codigo'>" + str(contexto) + "</div>"
            "<p><strong>Explicación:</strong> Estas asignaciones sustituyen las variables al evaluar la expresión.</p>"
            "</div>"
            "</div>"
        )
    else:
        paso3 = (
            "<div class='paso'>"
            "<h3>Paso 3: Contexto</h3>"
            "<div class='contenido-paso'>"
            "<p><strong>No se asignaron valores</strong> (evaluación simbólica).</p>"
            "</div>"
            "</div>"
        )
    pasos_exp.append(paso3)

    # 4 Optimización / simplificación
    paso4 = (
        "<div class='paso'>"
        "<h3>Paso 4: Optimización y simplificación</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Expresión simplificada:</strong></p>"
        "<div class='codigo'>" + str(ast_simplificado) + "</div>"
        "<p><strong>Explicación:</strong> El optimizador evaluó subexpresiones constantes (por ejemplo 2^2 → 4) "
        "y eliminó operaciones neutras como x * 1 o x + 0.</p>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso4)

    # 5 Evaluación numérica
    paso5 = (
        "<div class='paso'>"
        "<h3>Paso 5: Evaluación numérica</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Resultado final:</strong></p>"
        "<div class='resultado'>" + str(resultado) + "</div>"
        "<p><strong>Explicación:</strong> Con los valores dados, el evaluador recorrió el árbol aplicando las operaciones "
        "en orden de prioridad para obtener el resultado numérico.</p>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso5)

    # 6 Código C
    paso6 = (
        "<div class='paso'>"
        "<h3>Paso 6: Generación de código en C</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Código generado:</strong></p>"
        "<pre class='codigo-c'>" + codigo_c + "</pre>"
        "<p><strong>Explicación:</strong> Se generó una función <code>float calcular(...)</code> equivalente a la expresión. "
        "Se usa <code>pow()</code> para potencias no evaluadas directamente.</p>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso6)

    # 7 Notas
    paso7 = (
        "<div class='paso'>"
        "<h3>Paso 7: Notas finales</h3>"
        "<div class='contenido-paso'>"
        "<p><strong>Información adicional:</strong></p>"
        "<ul>"
        "<li>Los números se manejan internamente como float (por eso aparece .0)</li>"
        "<li>Puedes modificar <code>__str__</code> de <code>Numero</code> para mostrar enteros sin .0</li>"
        "<li>Este compilador aplica un análisis léxico, sintáctico, semántico, optimización y generación de código</li>"
        "</ul>"
        "</div>"
        "</div>"
    )
    pasos_exp.append(paso7)

    return pasos_exp


# ===========================================================
# RUTA PRINCIPAL
# ===========================================================
@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    error = None
    pasos = []
    explicacion = []
    
    # Valores para prellenar el formulario
    expresion_actual = ""
    valores_actuales = ""

    if request.method == 'POST':
        expresion = request.form.get('expresion', '').strip()
        valores_raw = request.form.get('valores', '').strip()
        
        # Guardar valores actuales para mostrarlos en el formulario
        expresion_actual = expresion
        valores_actuales = valores_raw

        try:
            # Validar que la expresión no esté vacía
            if not expresion:
                raise ValueError("Por favor, ingresa una expresión algebraica")

            # 1 Tokenización
            tokens = lexer(expresion)
            pasos.append(f"Tokens: {tokens}")

            # 2 Parsing (AST)
            parser = Parser(tokens)
            ast = parser.parse()
            pasos.append("Árbol de sintaxis (AST):<pre>" + imprimir_ast(ast) + "</pre>")

            # 3 Contexto
            contexto = {}
            if valores_raw.strip():
                try:
                    contexto = {k.strip(): float(v) for k, v in [pair.split('=') for pair in valores_raw.split(',')]}
                except Exception:
                    raise ValueError("Formato inválido en los valores. Use el formato x=2,y=3")

            validar_contexto([t[1] for t in tokens if t[0] == 'VARIABLE'], contexto)
            pasos.append(f"Valores asignados: {contexto}")

            # 4 Simplificación
            optimizador = Optimizador()
            ast_simplificado = optimizador.simplificar(ast)
            pasos.append(f"Expresión simplificada: {ast_simplificado}")

            # 5 Evaluación
            evaluador = Evaluador(contexto)
            resultado = evaluador.evaluar(ast_simplificado)
            pasos.append(f"Resultado numérico: {resultado}")

            # 6 Generación de código
            generador = GeneradorCodigo()
            variables = sorted(set(t[1] for t in tokens if t[0] == 'VARIABLE'))
            codigo_c = generador.generar_programa(ast_simplificado, variables)
            pasos.append("Código C generado:<pre>" + codigo_c + "</pre>")

            # 7 Construir explicación didáctica
            explicacion = construir_explicacion(tokens, ast, contexto, ast_simplificado, resultado, codigo_c)

        except Exception as e:
            error = str(e)

    return render_template('index.html', 
                         resultado=resultado, 
                         error=error, 
                         pasos=pasos, 
                         explicacion=explicacion,
                         expresion_actual=expresion_actual,
                         valores_actuales=valores_actuales)


# ===========================================================
#  MAIN
# ===========================================================
if __name__ == '__main__':
    app.run(debug=True)