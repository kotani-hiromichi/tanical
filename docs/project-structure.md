# プロジェクト構造

```
tanical/
├── docs/                          # ドキュメント
│   ├── requirements.md            # 要件仕様書
│   ├── project-structure.md       # プロジェクト構造
│   ├── setup-guide.md             # セットアップガイド
│   └── deployment-guide.md        # デプロイガイド
├── src/                           # ソースコード
│   ├── app.py                     # メインアプリケーション
│   ├── templates/                 # HTMLテンプレート
│   │   └── index.html
│   └── static/                    # 静的ファイル
│       └── style.css
├── tests/                         # テストコード
│   └── test_app.py
├── Dockerfile                     # Docker設定
├── .dockerignore                  # Docker除外ファイル
├── requirements.txt               # Python依存関係
├── .gitignore                     # Git除外ファイル
├── README.md                      # プロジェクト概要
└── docker-compose.yml             # ローカル開発用Docker Compose
```

## ファイル説明

### ドキュメント (docs/)
- **requirements.md**: プロジェクトの要件仕様
- **project-structure.md**: プロジェクト構造の説明
- **setup-guide.md**: Windows 11ローカル開発環境のセットアップ手順
- **deployment-guide.md**: GCP Cloud Runへのデプロイ手順

### ソースコード (src/)
- **app.py**: Flaskアプリケーションのメインファイル
- **templates/index.html**: メインのHTMLテンプレート
- **static/style.css**: CSSスタイルシート

### 設定ファイル
- **Dockerfile**: Dockerコンテナの設定
- **docker-compose.yml**: Windows 11ローカル開発用のDocker Compose設定
- **requirements.txt**: Pythonパッケージの依存関係
- **.gitignore**: Gitで除外するファイルの設定

### テスト (tests/)
- **test_app.py**: アプリケーションのテストコード（Windows対応）

## Windows 11対応の特徴
- コマンドプロンプト/ PowerShell対応
- WSL2環境での動作確認済み
- Docker Desktop for Windows最適化
- パス設定の自動調整
