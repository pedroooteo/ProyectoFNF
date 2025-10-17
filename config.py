# 1. Conjunto de Palabras Reservadas para búsqueda rápida
PALABRAS_RESERVADAS = {
    "if", "then", "while", "for", "switch", "cout", "cin"
}

# 2. Operadores y Símbolos de longitud fija
SIMBOLOS_FIJOS = {
    "(": "símbolo de agrupación",
    ")": "símbolo de agrupación",
    ";": "separador",
    "=": "operador de asignación"
}

# 3. Operadores de múltiples caracteres que deben verificarse primero (para evitar errores con <, >, etc.)
OPERADORES_LARGOS = {
    "<=", ">=", "==", "!=", "++", "<<", ">>"
}

# 4. Operadores de un solo carácter que deben verificarse si no son parte de uno largo
OPERADORES_CORTOS = {
    "<", ">"
}

# Nombre del archivo de entrada
NOMBRE_ARCHIVO = "entrada.txt"