import re 
# Importa el módulo de expresiones regulares (base del análisis léxico)

from Util.Constantes import SQL_KEYWORDS
# Importa una lista de palabras reservadas SQL desde otro archivo

class Token:
    # Clase que representa un token (unidad léxica)

    def __init__(self, tipo: str, valor: str):
        # Constructor del token
        self.tipo = tipo   # Tipo del token (PALABRA CLAVE, NUMERO, etc.)
        self.valor = valor # Valor real encontrado en el texto
        
    def __str__(self):
        # Método que define cómo se imprime el token
        return f"[{self.tipo}] '{self.valor}'"
        # Ejemplo de salida: [NUMERO] '123'


class AnalizadorLexico:
    # Clase principal del analizador léxico

    def __init__(self):
        # Constructor: define los patrones que reconocerá el analizador

        self.reservadas = [
            ("ESPACIO EN BLANCO", r"\s+"),
            # Detecta espacios, tabs y saltos de línea

            ("PALABRA CLAVE", r"\b(?:SELECT|FROM|WHERE|INSERT|UPDATE|DELETE|CREATE|TABLE|VALUES|AND|OR|NOT|LIKE|IN|BETWEEN|JOIN|INNER|LEFT|RIGHT|ON|AS|ORDER|BY|GROUP|HAVING|LIMIT|OFFSET|ASC|DESC|NULL|TRUE|FALSE)\b", re.IGNORECASE),
            # Detecta palabras reservadas SQL completas (no parciales)
            # \b asegura que sean palabras completas
            # re.IGNORECASE permite mayúsculas o minúsculas

            ("NUMERO", r"\d+(?:\.\d+)?(?:[eE][+-]?\d+)?"),
            # Detecta números enteros, decimales y en notación científica

            ("STRING", r"'(?:[^'\\]|\\.)*'"),
            # Detecta cadenas de texto entre comillas simples

            ("OPERADOR", r"<=|>=|<>|!=|==|[+\-*/=<>]"),
            # Detecta operadores matemáticos y de comparación

            ("CARACTER ESPECIAL", r"[(),.;]"),
            # Detecta caracteres especiales comunes en SQL

            ("IDENTIFICADOR", r"[a-zA-Z_][a-zA-Z0-9_]*"),
            # Detecta nombres de variables o tablas
            # Deben empezar con letra o guion bajo
        ]
        

    def analizar(self, codigo: str):
        # Método principal que analiza el texto de entrada

        tokens = []
        # Lista donde se guardarán los tokens encontrados

        errores = []
        # Lista donde se guardarán errores léxicos

        pos = 0
        # Posición actual dentro del texto

        while pos < len(codigo):
            # Recorre todo el texto carácter por carácter

            match = None
            # Variable para guardar coincidencias de regex

            for tipo, patron, *flags in self.reservadas:
                # Recorre todos los patrones definidos

                regex = re.compile(patron, *(flags if flags else []))
                # Compila el patrón con posibles flags (como IGNORECASE)

                match = regex.match(codigo, pos)
                # Intenta hacer match desde la posición actual

                if match:
                    # Si encuentra coincidencia

                    valor = match.group(0)
                    # Obtiene el texto que coincide con el patrón

                    if tipo == "ESPACIO EN BLANCO":
                        # Si es espacio, no se guarda como token
                        pos += len(valor)
                        # Avanza la posición
                        break
                        # Sale del ciclo y sigue analizando

                    if tipo == "IDENTIFICADOR" and valor.upper() in SQL_KEYWORDS:
                        # Si es identificador pero coincide con palabra reservada
                        tipo = "PALABRA CLAVE"
                        # Se reclasifica como palabra clave

                    tokens.append(Token(tipo, valor))
                    # Crea un token y lo agrega a la lista

                    pos += len(valor)
                    # Avanza la posición según el tamaño del token encontrado

                    break
                    # Sale del ciclo de patrones

            if not match:
                # Si ningún patrón coincidió

                caracter = codigo[pos]
                # Toma el carácter actual

                errores.append(f"Error léxico: carácter inesperado '{caracter}'")
                # Registra un error léxico

                tokens.append(Token("CARACTER DESCONOCIDO", caracter))
                # Aún así lo guarda como token desconocido

                pos += 1
                # Avanza un carácter para continuar

        return tokens, errores
        # Devuelve la lista de tokens y la lista de errores