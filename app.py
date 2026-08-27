import random
import io
import re
from flask import Flask, jsonify, send_from_directory
from barcode import EAN13
from barcode.writer import SVGWriter

app = Flask(__name__, static_folder='.')


def calcular_digito_verificador(doze_digitos):
    soma = sum(
        int(d) * (3 if i % 2 else 1)
        for i, d in enumerate(doze_digitos)
    )
    return (10 - (soma % 10)) % 10


@app.route('/')
def index():
    return send_from_directory('.', 'index.html')


@app.route('/style.css')
def css():
    return send_from_directory('.', 'style.css')


@app.route('/generate')
def generate():
    digitos = ''.join(str(random.randint(0, 9)) for _ in range(12))
    check = calcular_digito_verificador(digitos)
    codigo_completo = digitos + str(check)

    ean = EAN13(digitos, writer=SVGWriter())
    buffer = io.BytesIO()
    ean.write(buffer)
    svg = buffer.getvalue().decode('utf-8')

    # Remove XML declaration e DOCTYPE para o SVG poder ser inserido direto no HTML
    svg = re.sub(r'<\?xml[^?]*\?>', '', svg)
    svg = re.sub(r'<!DOCTYPE[^>]*>', '', svg).strip()

    return jsonify({'code': codigo_completo, 'svg': svg})


if __name__ == '__main__':
    app.run(debug=True, port=5000)
