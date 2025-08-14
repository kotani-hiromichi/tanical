# GCP Cloud Run デプロイガイド

## 前提条件
- Google Cloud Platform アカウント
- Google Cloud CLI (gcloud) インストール済み
- Docker Desktop インストール済み
- プロジェクトがローカルで動作確認済み

## デプロイ手順

### 1. Google Cloud CLI の設定
```cmd
# Google Cloud CLI にログイン
gcloud auth login

# プロジェクトの設定
gcloud config set project YOUR_PROJECT_ID

# リージョンの設定（推奨: asia-northeast1）
gcloud config set run/region asia-northeast1
```

### 2. 必要なAPIの有効化
```cmd
# Cloud Run API を有効化
gcloud services enable run.googleapis.com

# Container Registry API を有効化
gcloud services enable containerregistry.googleapis.com
```

### 3. Dockerイメージのビルドとプッシュ
```cmd
# イメージのビルド
docker build -t gcr.io/YOUR_PROJECT_ID/calculator-app .

# イメージをContainer Registryにプッシュ
docker push gcr.io/YOUR_PROJECT_ID/calculator-app
```

### 4. Cloud Runへのデプロイ
```cmd
# サービスをデプロイ
gcloud run deploy calculator-app \
  --image gcr.io/YOUR_PROJECT_ID/calculator-app \
  --platform managed \
  --region asia-northeast1 \
  --allow-unauthenticated \
  --port 5000
```

### 5. デプロイ確認
```cmd
# サービスの一覧を確認
gcloud run services list

# サービスの詳細を確認
gcloud run services describe calculator-app
```

## 環境変数の設定
```cmd
# 環境変数を設定
gcloud run services update calculator-app \
  --set-env-vars FLASK_ENV=production
```

## トラブルシューティング

### イメージのビルドエラー
```cmd
# ローカルでビルドテスト
docker build -t calculator-app .
docker run -p 5000:5000 calculator-app
```

### デプロイエラー
```cmd
# ログの確認
gcloud run services logs read calculator-app

# サービスの再デプロイ
gcloud run services replace service.yaml
```

### 権限エラー
```cmd
# 必要な権限の確認
gcloud projects get-iam-policy YOUR_PROJECT_ID
```

## 自動デプロイの設定

### GitHub Actions を使用する場合
`.github/workflows/deploy.yml` ファイルを作成：

```yaml
name: Deploy to Cloud Run

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    
    - name: Setup Google Cloud CLI
      uses: google-github-actions/setup-gcloud@v0
      with:
        project_id: ${{ secrets.GCP_PROJECT_ID }}
        service_account_key: ${{ secrets.GCP_SA_KEY }}
    
    - name: Build and Push Image
      run: |
        docker build -t gcr.io/${{ secrets.GCP_PROJECT_ID }}/calculator-app .
        docker push gcr.io/${{ secrets.GCP_PROJECT_ID }}/calculator-app
    
    - name: Deploy to Cloud Run
      run: |
        gcloud run deploy calculator-app \
          --image gcr.io/${{ secrets.GCP_PROJECT_ID }}/calculator-app \
          --platform managed \
          --region asia-northeast1 \
          --allow-unauthenticated
```

## コスト最適化
- 最小インスタンス数を0に設定
- 最大インスタンス数を適切に設定
- 不要なサービスは停止

## セキュリティ
- HTTPS通信の強制
- 適切なIAM権限の設定
- セキュリティスキャンの実施
