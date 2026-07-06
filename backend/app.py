import math
import os

from flask import Flask, render_template, request, jsonify

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, '..', 'frontend')

app = Flask(__name__, template_folder=os.path.join(FRONTEND_DIR, 'templates'))
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({'erro': 'Envie dados JSON válidos.'}), 400

    try:
        salario = float(data.get('salario'))
        dias_trabalhados = int(data.get('dias_trabalhados'))
        total_dias = int(data.get('total_dias'))

        if not math.isfinite(salario) or salario < 0:
            return jsonify({'erro': 'Salário inválido.'}), 400

        if dias_trabalhados < 0 or dias_trabalhados > 31:
            return jsonify({'erro': 'Quantidade de dias trabalhados inválida.'}), 400

        if total_dias < 1 or total_dias > 31:
            return jsonify({'erro': 'Total de dias do mês inválido.'}), 400

        if dias_trabalhados > total_dias:
            return jsonify({'erro': 'Dias trabalhados não podem exceder o total de dias do mês.'}), 400

    except (TypeError, ValueError):
        return jsonify({'erro': 'Preencha os campos corretamente.'}), 400

    valor_por_dia = salario / total_dias
    proporcional = valor_por_dia * dias_trabalhados

    return jsonify({
        'salario_bruto': round(salario, 2),
        'total_dias': total_dias,
        'dias_trabalhados': dias_trabalhados,
        'valor_por_dia': round(valor_por_dia, 2),
        'salario_proporcional': round(proporcional, 2),
    })


if __name__ == '__main__':
    app.run(debug=False)
