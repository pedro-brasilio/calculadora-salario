import unittest

from app import app


class CalcularTestCase(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def post_json(self, payload):
        return self.client.post('/calcular', json=payload)

    def post_raw(self, raw_body):
        return self.client.post(
            '/calcular', data=raw_body, content_type='application/json'
        )

    def test_calculo_valido(self):
        resp = self.post_json({'salario': 3000, 'dias_trabalhados': 15, 'total_dias': 30})
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data['salario_proporcional'], 1500.0)

    def test_json_invalido(self):
        resp = self.post_raw('isso nao e json')
        self.assertEqual(resp.status_code, 400)
        self.assertIn('erro', resp.get_json())

    def test_json_enviado_como_lista(self):
        resp = self.post_raw('[1, 2, 3]')
        self.assertEqual(resp.status_code, 400)
        self.assertIn('erro', resp.get_json())

    def test_salario_negativo(self):
        resp = self.post_json({'salario': -100, 'dias_trabalhados': 10, 'total_dias': 30})
        self.assertEqual(resp.status_code, 400)

    def test_salario_nan(self):
        resp = self.post_raw('{"salario": NaN, "dias_trabalhados": 10, "total_dias": 30}')
        self.assertEqual(resp.status_code, 400)

    def test_salario_infinito(self):
        resp = self.post_raw('{"salario": Infinity, "dias_trabalhados": 10, "total_dias": 30}')
        self.assertEqual(resp.status_code, 400)

    def test_dias_negativos(self):
        resp = self.post_json({'salario': 3000, 'dias_trabalhados': -1, 'total_dias': 30})
        self.assertEqual(resp.status_code, 400)

    def test_dias_acima_de_31(self):
        resp = self.post_json({'salario': 3000, 'dias_trabalhados': 32, 'total_dias': 30})
        self.assertEqual(resp.status_code, 400)

    def test_campo_ausente(self):
        resp = self.post_json({'salario': 3000, 'total_dias': 30})
        self.assertEqual(resp.status_code, 400)


if __name__ == '__main__':
    unittest.main()
