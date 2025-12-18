from flask import Flask, render_template, request
import math

app = Flask(__name__)

def suma(x,y):
  resultado = x + y 
  return resultado 

def raiz_cuadrada(x):
    return math.sqrt(x)

def potencia(x, y):
    return math.pow(x, y)

def logaritmo_natural(x):
    return math.log(x)

def resta(x,y):
  resultado = x - y 
  return resultado

def multiplicacion(x,y):
  resultado = x * y 
  return resultado 

def dividir(x, y):
    if y == 0:
        return "Error: No se puede dividir entre cero."
    else:
        return x / y

# --- LA RUTA PRINCIPAL ---
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None # Inicialmente no hay resultado
    
    # Si el usuario apretó un botón (método POST)
    if request.method == "POST":
        try:
            operacion = request.form['operacion']
            # 'float' convierte el texto a número decimal
            val1 = float(request.form['numero1'])

            val2 = 0 # Valor por defecto
            if operacion not in ['raiz_cuadrada', 'logaritmo_natural']:
                val2 = float(request.form['numero2'])
       
            
            # 2. Vemos qué botón apretó (el 'value' del botón)
            

            # 3. Ejecutamos tu lógica
            if operacion == 'sumar':
                resultado = suma(val1, val2)
            elif operacion == 'restar':
                resultado = resta(val1, val2)
            elif operacion == 'multiplicar':
                resultado = multiplicacion(val1, val2)
            elif operacion == 'dividir':
                resultado = dividir(val1, val2)
            elif operacion == 'raiz_cuadrada':
                if val1 < 0:
                    resultado = "Error: Raíz negativa"
                else:
                    resultado = math.sqrt(val1)
            elif operacion == 'potencia':
                resultado = math.pow(val1, val2)
            elif operacion == 'logaritmo_natural':
                if val1 <= 0:
                    resultado = "Error: Log <= 0"
                else:
                    resultado = math.log(val1)


        except ValueError:
            resultado = "Error: Por favor ingresa números válidos"

    # Renderizamos la página y enviamos el resultado (si existe)
    return render_template("index.html", resultado_calculado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
    