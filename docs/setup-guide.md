# ローカル開発環境セットアップガイド

## 前提条件
- Windows 11
- Docker Desktop インストール済み
- Python 3.9以上
- Git

## セットアップ手順

### 1. プロジェクトのクローン
```cmd
git clone <repository-url>
cd tanical
```

### 2. 仮想環境の作成（オプション）
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. 依存関係のインストール
```cmd
pip install -r requirements.txt
```

### 4. ローカルでの実行

#### 方法1: Python直接実行
```cmd
cd src
python app.py
```

#### 方法2: Docker Compose使用
```cmd
docker-compose up --build
```

### 5. アクセス確認
ブラウザで `http://localhost:5000` にアクセス

## 開発時の注意事項
- コード変更後は自動的にリロードされます
- ログはコンソールに出力されます
- エラーが発生した場合は、ログを確認してください

## トラブルシューティング

### ポート5000が使用中の場合
```cmd
# 使用中のプロセスを確認
netstat -ano | findstr :5000

# プロセスを終了（PIDは上記コマンドで確認）
taskkill /PID <PID> /F
```

### Docker関連のエラー
```cmd
# Dockerイメージを再ビルド
docker-compose down
docker-compose up --build
```

### Python環境の問題
```cmd
# 仮想環境を再作成
rmdir /s venv
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### WSL2関連の問題
```cmd
# WSL2の状態確認
wsl --status

# Docker Desktopの設定でWSL2バックエンドが有効になっているか確認
```

## 開発ワークフロー

### 1. 機能開発
1. 新しい機能ブランチを作成
2. コードを実装
3. テストを実行
4. ローカルで動作確認

### 2. テスト実行
```cmd
# 単体テストの実行
python -m pytest tests/

# カバレッジ付きテスト
python -m pytest tests/ --cov=src
```

### 3. コード品質チェック
```cmd
# コードフォーマット
black src/
flake8 src/
```

## 環境変数
開発環境では以下の環境変数が設定されています：
- `FLASK_ENV=development`: 開発モード
- `FLASK_DEBUG=1`: デバッグモード有効

## Windows固有の注意事項

### PowerShell使用時
PowerShellを使用する場合は、以下のコマンドを使用してください：
```powershell
# 仮想環境のアクティベート
.\venv\Scripts\Activate.ps1

# 実行ポリシーの変更が必要な場合
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### パス設定
Windowsでは、パスの区切り文字が `\` になりますが、Docker Composeでは `/` を使用します。
