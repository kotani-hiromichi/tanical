from flask import Flask, render_template, request, jsonify
import logging

# ログ設定
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

def calculate(num1, num2, operation):
    """四則演算を実行する関数"""
    try:
        num1 = float(num1)
        num2 = float(num2)
        
        if operation == '+':
            result = num1 + num2
        elif operation == '-':
            result = num1 - num2
        elif operation == '*':
            result = num1 * num2
        elif operation == '/':
            if num2 == 0:
                raise ValueError("ゼロ除算はできません")
            result = num1 / num2
        else:
            raise ValueError("無効な演算子です")
        
        return {"success": True, "result": result}
    
    except ValueError as e:
        return {"success": False, "error": str(e)}
    except Exception as e:
        logger.error(f"計算エラー: {e}")
        return {"success": False, "error": "計算中にエラーが発生しました"}

@app.route('/')
def index():
    """メインページ"""
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate_api():
    """計算APIエンドポイント"""
    try:
        data = request.get_json()
        num1 = data.get('num1')
        num2 = data.get('num2')
        operation = data.get('operation')
        
        if not all([num1, num2, operation]):
            return jsonify({"success": False, "error": "必要なパラメータが不足しています"}), 400
        
        result = calculate(num1, num2, operation)
        return jsonify(result)
    
    except Exception as e:
        logger.error(f"API エラー: {e}")
        return jsonify({"success": False, "error": "サーバーエラーが発生しました"}), 500

@app.route('/health')
def health_check():
    """ヘルスチェックエンドポイント"""
    return jsonify({"status": "healthy"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
