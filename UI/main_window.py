import tkinter as tk
# Importa la librería principal de interfaces gráficas (Tkinter)

from tkinter import filedialog, messagebox
# filedialog → permite abrir ventanas para seleccionar archivos
# messagebox → permite mostrar mensajes (errores, avisos, etc.)

from Core.Logica import AnalizadorLexico
# Importa la clase que contiene la lógica del analizador léxico

from Core.ActionsBotton import Actions
# Importa la clase que contiene la lógica de los botones (abrir archivo, analizar, etc.)

##from UI.styles from configurar_estilos
# aqui se va a importar los estilos para los botones y otros elementos visuales

class MainWindow:
    # Clase principal que representa la ventana de la aplicación

    def __init__(self, root):
        # Constructor de la clase, recibe la ventana principal (root)

        self.root = root
        # Guarda la referencia de la ventana principal

        self.root.title("Mini Analizador SQL (POO)")
        # Título de la ventana

        self.root.geometry("600x450")
        # Tamaño de la ventana (ancho x alto)

        self.root.configure(bg="#f0f0f0")
        # Color de fondo de la ventana

        self.analizador = AnalizadorLexico()
        # Crea una instancia del analizador léxico

        self.lexer = self.analizador
        # (lexer) para el analizador, útil para usarlo en otras partes

        self.actions = Actions(self)
        # Crea una instancia de la clase Actions y le pasa esta ventana (self)
        # Esto permite que Actions acceda a los elementos de la interfaz

        self.actions.analizador = self.analizador
        # Le pasa el analizador a la clase Actions para que pueda usarlo

        
        self.crear_interfaz()
        # Llama al método que construye toda la interfaz gráfica

    def crear_interfaz(self):
        # Método que construye todos los componentes visuales

        frame = tk.Frame(self.root, bg="#f0f0f0")
        # Crea un contenedor (frame) dentro de la ventana principal

        frame.pack(padx=15, pady=15, fill="both", expand=True)
        # Posiciona el frame con márgenes y permite que se expanda

        tk.Label(frame, text="Entrada SQL", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor="w")
        # Etiqueta (texto) que indica donde se ingresa el código SQL

        self.entrada = tk.Text(frame, height=6, bd=3, relief="solid", font=("Consolas", 11))
        # Cuadro de texto donde el usuario escribe o carga el código SQL

        self.entrada.pack(fill="x", pady=5)
        # Posiciona el cuadro de texto horizontalmente

        
        
#####Estilos de botones separar
        frame_botones = tk.Frame(frame, bg="#f0f0f0")
        # Frame que agrupa los botones

        frame_botones.pack(pady=5)
        # Posiciona el frame de botones

        tk.Button(
            frame_botones,
            text="Abrir archivo .txt",
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.actions.abrir_archivo
            # Cuando se hace clic, ejecuta el método abrir_archivo de Actions
        ).pack(side="left", padx=5)
        # Coloca el botón a la izquierda con separación

        tk.Button(
            frame_botones,
            text="Analizar",
            bg="#2196F3",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.actions.ejecutar_analisis
            # Ejecuta el análisis léxico cuando se presiona
        ).pack(side="left", padx=5)

        tk.Label(frame, text="Resultado", font=("Arial", 12, "bold"), bg="#f0f0f0").pack(anchor="w", pady=(10, 0))
        # Etiqueta para la sección de resultados

        self.salida = tk.Text(frame, height=10, bd=3, relief="solid", font=("Consolas", 11))
        # Cuadro de texto donde se mostrarán los resultados del análisis

        self.salida.pack(fill="both", expand=True, pady=5)
        # Hace que el área de salida se expanda y ocupe el espacio disponible