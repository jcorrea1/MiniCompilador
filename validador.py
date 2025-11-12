def validar_contexto(variables, contexto):
    faltantes = [v for v in variables if v not in contexto]
    if faltantes:
        raise ValueError(f"Faltan valores para: {', '.join(faltantes)}")