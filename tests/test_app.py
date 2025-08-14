import unittest
import json
import sys
import os

# プロジェクトルートをパスに追加
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.app import app, calculate

class CalculatorAppTest(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_index_page(self):
        """メインページが正常に表示されることをテスト"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_health_check(self):
        """ヘルスチェックエンドポイントのテスト"""
        response = self.app.get('/health')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'healthy')

    def test_calculate_addition(self):
        """加算のテスト"""
        result = calculate(5, 3, '+')
        self.assertTrue(result['success'])
        self.assertEqual(result['result'], 8)

    def test_calculate_subtraction(self):
        """減算のテスト"""
        result = calculate(10, 4, '-')
        self.assertTrue(result['success'])
        self.assertEqual(result['result'], 6)

    def test_calculate_multiplication(self):
        """乗算のテスト"""
        result = calculate(6, 7, '*')
        self.assertTrue(result['success'])
        self.assertEqual(result['result'], 42)

    def test_calculate_division(self):
        """除算のテスト"""
        result = calculate(15, 3, '/')
        self.assertTrue(result['success'])
        self.assertEqual(result['result'], 5)

    def test_division_by_zero(self):
        """ゼロ除算のテスト"""
        result = calculate(10, 0, '/')
        self.assertFalse(result['success'])
        self.assertIn('ゼロ除算', result['error'])

    def test_invalid_operation(self):
        """無効な演算子のテスト"""
        result = calculate(5, 3, '%')
        self.assertFalse(result['success'])
        self.assertIn('無効な演算子', result['error'])

    def test_calculate_api_addition(self):
        """API経由での加算テスト"""
        response = self.app.post('/calculate',
                               data=json.dumps({'num1': 5, 'num2': 3, 'operation': '+'}),
                               content_type='application/json')
        data = json.loads(response.data)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(data['success'])
        self.assertEqual(data['result'], 8)

    def test_calculate_api_missing_params(self):
        """パラメータ不足のテスト"""
        response = self.app.post('/calculate',
                               data=json.dumps({'num1': 5, 'operation': '+'}),
                               content_type='application/json')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
