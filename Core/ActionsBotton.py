from tkinter import filedialog, messagebox
# filedialog → permite abrir ventanas para seleccionar archivos
# messagebox → permite mostrar mensajes emergentes (errores, avisos, etc.)

import tkinter as tk
# Importa la librería principal de interfaces gráficas (Tkinter)

class Actions:
    # Clase que contiene la lógica de los botones de la interfaz

    def __init__(self, main_window):
        # Constructor de la clase
        self.main_window = main_window
        # Guarda una referencia a la ventana principal
        # Esto permite acceder a sus componentes (entrada, salida, etc.)
        
        
        
####Logica de los botones
    def abrir_archivo(self):
        # Método que se ejecuta al presionar el botón "Abrir archivo"

        ruta = filedialog.askopenfilename(
            title="seleccionar archivo SQL",
            # Título de la ventana de selección

            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
            # Filtros de archivos: solo .txt o cualquier archivo
        )

        if not ruta:
            # Si el usuario cancela la selección (no elige archivo)
            return
            # Sale del método sin hacer nada
        
        try:
            # Bloque para manejar posibles errores al abrir el archivo

            with open(ruta, "r", encoding="utf-8") as f:
                # Abre el archivo en modo lectura con codificación UTF-8

                contenido = f.read()
                # Lee todo el contenido del archivo
                
                self.main_window.entrada.delete("1.0", tk.END)
                # Borra cualquier texto previo en el área de entrada

                self.main_window.entrada.insert("1.0", contenido)
                # Inserta el contenido del archivo en el área de entrada
                
                self.ejecutar_analisis()
                # Ejecuta automáticamente el análisis del texto cargado

        except Exception as e:
            # Si ocurre algún error (archivo dañado, permisos, etc.)

            messagebox.showerror("Error", f"No se pudo abrir el archivo: \n{str(e)}")
            # Muestra un mensaje de error con la descripción


    def ejecutar_analisis(self):
        # Método que se ejecuta al presionar el botón "Analizar"

        codigo = self.main_window.entrada.get("1.0", tk.END).strip()
        # Obtiene todo el texto del área de entrada
        # "1.0" → desde la primera línea, primer carácter
        # tk.END → hasta el final
        # strip() → elimina espacios en blanco al inicio y final

        if not codigo:
            # Si el texto está vacío

            messagebox.showwarning("Aviso", "No hay texto para analizar")
            # Muestra advertencia al usuario

            return
            # Sale del método

        self.main_window.salida.delete("1.0", tk.END)
        # Limpia el área de salida antes de mostrar nuevos resultados

####
####
        tokens, errores = self.main_window.lexer.analizar(codigo)
        # Llama al analizador léxico
        # Recibe:
        # tokens → lista de tokens encontrados
        # errores → lista de errores léxicos

        self.main_window.salida.insert(tk.END, "Tokens encontrados\n\n")
        # Escribe un encabezado en el área de salida

        for token in tokens:
            # Recorre todos los tokens generados

            self.main_window.salida.insert(tk.END, str(token) + "\n")
            # Inserta cada token en el área de salida
            # str(token) usa el método __str__ de la clase Token