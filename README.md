Motor de Análisis de Tokens (Simulador de Autómata Finito)

Este proyecto es una aplicación web desarrollada en Python que simula el comportamiento de un Autómata Finito (AF) para realizar análisis léxico. La aplicación permite a los usuarios cargar archivos de texto (.txt) y procesa cada línea para extraer, identificar y clasificar los diferentes tokens que la componen, mostrando los resultados de manera clara y ordenada.

![Imagen de la interfaz del analizador de tokens]

✨ Características Principales

Interfaz Web Interactiva: Construida con Flask, ofrece una experiencia de usuario amigable y moderna.

Carga de Múltiples Archivos: Permite seleccionar y analizar varios archivos .txt en una sola operación.

Análisis Léxico Detallado: Clasifica los tokens en categorías como:

Palabras reservadas

Identificadores

Operadores (relacionales, de asignación, de flujo, etc.)

Cadenas numéricas y de texto

Símbolos de agrupación y separadores

Fondo Animado: Interfaz con una estética de ciberseguridad para una experiencia más inmersiva.

Diseño Modular: El código está separado en lógica (analizador.py), configuración (config.py) y la aplicación web (app.py), lo que facilita su mantenimiento y expansión.

🛠️ Tecnologías Utilizadas

Backend: Python 3, Flask

Frontend: HTML5, CSS3, JavaScript (para interactividad)

Estructura del Proyecto:

mi_analizador_web/
├── app.py                # Servidor web Flask
├── analizador.py         # Lógica del análisis léxico
├── config.py             # Definiciones de tokens
├── static/
│   └── style.css         # Hoja de estilos
├── templates/
│   └── index.html        # Plantilla HTML
└── uploads/              # Carpeta para archivos subidos


🚀 Cómo Ejecutar el Proyecto

Sigue estos pasos para poner en marcha la aplicación en tu máquina local.

Prerrequisitos

Tener Python 3 instalado.

Tener pip (el gestor de paquetes de Python).

Pasos

Clona o descarga este repositorio en tu computadora.

Instala la única dependencia (Flask). Abre una terminal en la carpeta del proyecto y ejecuta:

pip install Flask


Ejecuta la aplicación. En la misma terminal, corre el siguiente comando:

python app.py


Abre tu navegador. Ve a la siguiente dirección:

[http://127.0.0.1:5000](http://127.0.0.1:5000)


¡Y listo! Ahora puedes subir tus archivos .txt para analizarlos.