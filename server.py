from flask import Flask, render_template, session, redirect, url_for, request
app = Flask(__name__)
app.secret_key = 'megustaaprenderprogramacion'

@app.route('/')
def ruta_inicio():

    session['visitas'] = session.get('visitas', 0) + 1
    if 'reinicios' not in session:
        session['reinicios'] = 0
    return render_template('index.html', contador=session['visitas'],resets=session['reinicios'])

@app.route('/incrementar_dos')
def incrementar_dos():
    session['visitas'] = session.get('visitas', 0) + 1
    return redirect(url_for('ruta_inicio'))

@app.route('/reiniciar')
def reiniciar():
    session['visitas'] = 0
    session['reinicios'] = session.get('reinicios', 0) + 1
    return redirect(url_for('ruta_inicio'))

@app.route('/sumar', methods=['POST'])
def sumar_custom():
    try:
        cantidad_sumar = int(request.form['numero_custom'])
    except ValueError:
        cantidad_sumar = 0
    session['visitas'] = session.get('visitas', 0) + (cantidad_sumar)-1
    return redirect(url_for('ruta_inicio'))

@app.route('/destruir_sesion')
def destruir_sesion():
    session.clear() 
    return redirect(url_for('ruta_inicio'))

if __name__ == "__main__":
    app.run(debug=True)