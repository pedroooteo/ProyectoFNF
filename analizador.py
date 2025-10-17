# analizador.py

# Usamos 'from config import *' para acceder directamente a las variables 
# sin el prefijo 'config.' (ej: usamos PALABRAS_RESERVADAS en lugar de config.PALABRAS_RESERVADAS).
from config import *

# =======================================================
# Funciones principales
# =======================================================

def clasificar_token(token):
    # ¡Las variables ahora se usan directamente sin 'config.'!
    if not token:
        return "ERROR: Token vacío"
        
    # 1. Palabras Reservadas
    if token in PALABRAS_RESERVADAS:
        return "palabra reservada"
        
    # 2. Símbolos Fijos (Esto clasifica el operador '=' correctamente)
    if token in SIMBOLOS_FIJOS:
        return SIMBOLOS_FIJOS[token]
        
    # 3. Operadores Largos y Cortos
    if token in OPERADORES_LARGOS or token in OPERADORES_CORTOS:
        if token == "++":
            return "operador de incremento"
        elif token == "<<" or token == ">>":
            return "operador de flujo"
        # ¡IMPORTANTE! Se ELIMINA el chequeo 'elif token == "="', 
        # porque ya fue clasificado en SIMBOLOS_FIJOS.
        else:
            # Si no es ++, <<, >>, ni =, debe ser un operador relacional (<, >, <=, >=, ==, !=)
            return "operador relacional"
            
    # 4. Cadenas de Texto
    if token.startswith('"') and token.endswith('"') and len(token) >= 2:
        return "cadena de texto"
        
    # 5. Cadenas Numéricas
    if token.isdigit():
        return "cadena numérica"
        
    # 6. Identificadores
    if token[0].isalpha() and all(c.isalnum() for c in token[1:]):
        return "identificador"
        
    return "ERROR: Token desconocido"

def analizador_lexico(sentencia):
    # El cuerpo de la función tokenizador se mantiene casi idéntico.
    tokens = []
    i = 0
    n = len(sentencia)

    while i < n:
        char = sentencia[i]
        
        # 1. Ignorar espacios
        if char.isspace():
            i += 1
            continue

        # 2. Identificadores/Reservadas
        if char.isalpha():
            j = i
            while j < n and sentencia[j].isalnum():
                j += 1
            token = sentencia[i:j]
            tokens.append((token, clasificar_token(token)))
            i = j
            continue
        
        # 3. Numéricas
        if char.isdigit():
            j = i
            while j < n and sentencia[j].isdigit():
                j += 1
            token = sentencia[i:j]
            tokens.append((token, clasificar_token(token)))
            i = j
            continue

        # 4. Cadenas de Texto
        if char == '"':
            j = i + 1
            try:
                cierre = sentencia.index('"', j)
                token = sentencia[i:cierre+1]
                tokens.append((token, clasificar_token(token)))
                i = cierre + 1
            except ValueError:
                tokens.append((sentencia[i:], "ERROR: Cadena de texto no cerrada"))
                break 
            continue

        # 5. Operadores y Símbolos
        operador_2 = sentencia[i:i+2]
        if operador_2 in OPERADORES_LARGOS: # Sin prefijo 'config.'
            tokens.append((operador_2, clasificar_token(operador_2)))
            i += 2
            continue

        operador_1 = char
        if operador_1 in SIMBOLOS_FIJOS or operador_1 in OPERADORES_CORTOS: # Sin prefijo 'config.'
            tokens.append((operador_1, clasificar_token(operador_1)))
            i += 1
            continue
        
        # 6. Símbolo desconocido
        tokens.append((char, "ERROR: Símbolo no reconocido"))
        i += 1

    return tokens