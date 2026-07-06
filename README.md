# Calculadora de Salário por Dias Trabalhados

Aplicação web desenvolvida para calcular o salário proporcional de acordo com os dias trabalhados em determinado mês.

O usuário informa o salário bruto mensal, seleciona no calendário os dias trabalhados e recebe uma estimativa do valor proporcional a receber.

> **Observação:** os valores calculados são estimativas para consulta. A aplicação não considera descontos, adicionais, benefícios, impostos ou regras específicas de contrato de trabalho.

## Funcionalidades

- Inserção do salário bruto mensal;
- Calendário para seleção dos dias trabalhados;
- Navegação entre meses;
- Seleção rápida de dias úteis ou de todos os dias do mês;
- Limpeza da seleção realizada;
- Cálculo automático do valor diário;
- Exibição do salário proporcional;
- Validação de salário, total de dias do mês e quantidade de dias selecionados;
- Interface responsiva para uso em computador e celular.

## Cálculo utilizado

A aplicação utiliza a seguinte lógica:

```text
valor por dia = salário bruto mensal ÷ total de dias do mês
salário proporcional = valor por dia × dias trabalhados
```

## Tecnologias utilizadas

- Python
- Flask
- HTML
- CSS
- JavaScript

## Estrutura do projeto

```text
calculadora-salario/
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── test_app.py
├── frontend/
│   └── templates/
│       └── index.html
├── .gitignore
└── README.md
```

## Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/pedro-brasilio/calculadora-salario.git
cd calculadora-salario
```

### 2. Crie e ative um ambiente virtual (opcional, mas recomendado)

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r backend/requirements.txt
```

### 4. Execute a aplicação

```bash
cd backend
python app.py
```

## API

A aplicação possui uma rota `POST /calcular` que recebe os seguintes dados em JSON:

```json
{
  "salario": 3000,
  "dias_trabalhados": 15,
  "total_dias": 30
}
```

Exemplo de resposta:

```json
{
  "salario_bruto": 3000.0,
  "total_dias": 30,
  "dias_trabalhados": 15,
  "valor_por_dia": 100.0,
  "salario_proporcional": 1500.0
}
```

## Próximas melhorias

- Considerar descontos de INSS e imposto de renda;
- Incluir adicional noturno, horas extras e faltas;
- Permitir exportar o resultado em PDF;
- Salvar histórico de cálculos;
- Publicar uma versão online da aplicação.

## Autor

Desenvolvido por **Pedro Luciano Brasilio dos Santos**.
