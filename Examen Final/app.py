from flask import Flask, render_template, request
app = Flask(__name__)
@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    if request.method == 'POST':
        nombre = request.form['nombre']
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        precio_tarro = 9000
        total = cantidad * precio_tarro
        descuento = 0
        if edad >= 18 and edad <= 30:
            descuento = 0.15
        elif edad > 30:
            descuento = 0.25
        total_descuento = total * descuento
        total_pagar = total - total_descuento
        resultado = {
            'nombre': nombre,
            'total': total,
            'descuento': total_descuento,
            'pagar': total_pagar
        }
    return render_template('ejercicio1.html', resultado=resultado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    mensaje = ""
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        if usuario == "juan" and password == "admin":
            mensaje = "Bienvenido Administrador juan"
        elif usuario == "pepe" and password == "user":
            mensaje = "Bienvenido Usuario pepe"
        else:
            mensaje = "Usuario y/o contraseña incorrectos"
    return render_template('ejercicio2.html', mensaje=mensaje)

if __name__ == '__main__':
    app.run()