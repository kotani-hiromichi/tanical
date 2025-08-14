# 四則演算Webアプリ

GCP Cloud Runを使用した超簡易四則演算Webアプリケーションです。

## 機能
- 基本的な四則演算（加算、減算、乗算、除算）
- シンプルで使いやすいWebインターフェース
- エラーハンドリング（ゼロ除算、無効な入力など）

## 技術スタック
- **バックエンド**: Python Flask
- **フロントエンド**: HTML, CSS, JavaScript
- **コンテナ**: Docker
- **デプロイ**: GCP Cloud Run
- **開発環境**: Windows 11

## クイックスタート

### ローカル開発
```cmd
# 依存関係のインストール
pip install -r requirements.txt

# アプリケーションの起動
cd src
python app.py
```

### Docker使用
```cmd
# Docker Composeで起動
docker-compose up --build
```

ブラウザで `http://localhost:5000` にアクセスしてください。

## ドキュメント
詳細なドキュメントは `docs/` フォルダーを参照してください：
- [要件仕様書](docs/requirements.md)
- [セットアップガイド](docs/setup-guide.md)
- [プロジェクト構造](docs/project-structure.md)

## ライセンス
MIT License
