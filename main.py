from flask import Flask, request, jsonify
import math

app = Flask(__name__)

@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        operacion = request.json.get('operacion')
        resultado = eval(operacion, {"__builtins__": None}, math.__dict__)
        return jsonify({'resultado': resultado})
    except Exception:
        return jsonify({'error': 'Error en la operación, por favor intenta de nuevo.'})

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)