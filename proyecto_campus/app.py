from flask import Flask, render_template, request 

app = Flask(__name__)

# Definimos las credenciales de prueba (Luego esto saldrá de una base de datos SQL)
USUARIO_TEST = "12345678"
CLAVE_TEST = "admin123"

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Capturamos lo que el alumno escribió en el login.html
        usuario_ingresado = request.form.get('dni')
        clave_ingresada = request.form.get('password')
        
        # Lógica de validación
        if usuario_ingresado == USUARIO_TEST and clave_ingresada == CLAVE_TEST:
            # Si todo está OK, al Dashboard
            return render_template('dashboard.html')
        else:
            # Si falla, a la nueva página de error con estilo institucional
            return render_template('error.html')
            
    # Si entra por GET (normal), mostramos el login
    return render_template('login.html')

if __name__ == '__main__':
    # host='0.0.0.0' permite acceso desde el celular en la misma red Wi-Fi
    # port=5000 es el puerto por defecto, podés usar 8080 si ese falla
    app.run(debug=True, host='0.0.0.0', port=5000)