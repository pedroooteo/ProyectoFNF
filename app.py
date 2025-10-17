import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

# Importamos tu función principal del analizador
from analizador import analizador_lexico

# Inicializamos la aplicación Flask
app = Flask(__name__)

# Configuración para la subida de archivos
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ruta principal de la aplicación
@app.route('/', methods=['GET', 'POST'])
def principal():
    if request.method == 'POST':
        # Verificar si se subió un archivo
        if 'archivo' not in request.files:
            return redirect(request.url)
        
        file = request.files['archivo']

        if file.filename == '':
            return redirect(request.url)

        if file:
            # Guardamos el archivo de forma segura
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            # ------------ ¡AQUÍ OCURRE LA MAGIA! ------------
            # 1. Leemos el archivo guardado
            resultados_completos = ""
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    for i, linea in enumerate(f):
                        sentencia = linea.strip()
                        if not sentencia:
                            continue
                        
                        resultados_completos += "="*50 + "\n"
                        resultados_completos += f"Sentencia {i+1}: {sentencia}\n"
                        resultados_completos += "Clasificación:\n"
                        
                        # 2. Llamamos a tu analizador
                        tokens = analizador_lexico(sentencia)
                        
                        # 3. Formateamos la salida para mostrarla en la web
                        for token, clasificacion in tokens:
                            resultados_completos += f"{token:<15} → {clasificacion}\n"
                        resultados_completos += "\n"
            except Exception as e:
                resultados_completos = f"Error al procesar el archivo: {e}"
            # ----------------------------------------------------
            
            # 4. Enviamos los resultados al HTML para que los muestre
            return render_template('index.html', resultados=resultados_completos)

    # Si el método es GET, simplemente muestra la página
    return render_template('index.html', resultados=None)

# Esto permite ejecutar la aplicación
if __name__ == '__main__':
    # Creamos la carpeta 'uploads' si no existe
    if not os.path.exists(UPLOAD_FOLDER):
        os.makedirs(UPLOAD_FOLDER)
    app.run(debug=True) # debug=True ayuda a ver errores mientras desarrollas