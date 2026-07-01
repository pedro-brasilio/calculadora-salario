from flask import Flask, render_template, request, jsonify

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json(silent=True) or {}

    try:
        salario = float(data.get('salario'))
        dias_trabalhados = int(data.get('dias_trabalhados'))
        total_dias = int(data.get('total_dias'))
    except (TypeError, ValueError):
        return jsonify({'erro': 'Dados inválidos.'}), 400

    if salario <= 0:
        return jsonify({'erro': 'Informe um salário válido.'}), 400
    if total_dias <= 0:
        return jsonify({'erro': 'Total de dias do mês inválido.'}), 400
    if dias_trabalhados <= 0 or dias_trabalhados > total_dias:
        return jsonify({'erro': 'Quantidade de dias trabalhados inválida.'}), 400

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
    app.run(debug=True)
