# Learn English Site

英語学習アプリケーション - パターンプラクティスと音声合成機能を提供します。

## 技術スタック

- **Frontend**: React
- **Backend**: FastAPI (Python)
- **Database**: MySQL 8
- **Text-to-Speech**: Azure Cognitive Services Speech API
- **Container**: Docker & Docker Compose

## セットアップ手順

### 1. 前提条件

- Docker および Docker Compose がインストールされていること
- Azure Cognitive Services のサブスクリプションキー（Speech API用）

### 2. 環境変数の設定

1. `.env.example` をコピーして `.env` ファイルを作成します：

```bash
cp .env.example .env
```

2. `.env` ファイルを編集して、実際の認証情報を設定します：

```env
# Azure Speech API Configuration
AZURE_SPEECH_KEY=your_actual_azure_speech_api_key
AZURE_SPEECH_REGION=japaneast

# MySQL Database Configuration
MYSQL_ROOT_PASSWORD=your_secure_password
MYSQL_DATABASE=learn_english
```

### 3. アプリケーションの起動

```bash
# コンテナをビルドして起動
docker-compose up --build

# バックグラウンドで起動する場合
docker-compose up -d --build
```

### 4. アクセス

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8765
- **MySQL**: localhost:3306

### 5. アプリケーションの停止

```bash
docker-compose down
```

## プロジェクト構造

```
.
├── backend/              # FastAPI バックエンド
│   ├── backend.py       # メインAPIサーバー
│   ├── CallText2SpeechAzure.py  # Azure TTS連携
│   ├── GetExecutionData.py      # 実行データ取得
│   ├── GetMasterData.py         # マスターデータ取得
│   └── mainPatternPractice.py   # パターンプラクティス処理
├── frontend/            # React フロントエンド
│   └── src/
│       ├── App.js
│       ├── Dashboard.js
│       ├── PagePtp.js   # パターンプラクティスページ
│       └── PageSdw.js   # シャドーイングページ
├── db/                  # データベース初期化スクリプト
│   ├── 01_CREATE_DATABASE.sql
│   ├── 02_CREATE_TABLE.sql
│   └── 03_INSERT_TABLE.sql
├── docker-compose.yml
└── .env                 # 環境変数（Git管理外）
```

## セキュリティに関する注意事項

⚠️ **重要**: `.env` ファイルは機密情報を含むため、**絶対にGitリポジトリにコミットしないでください**。

- `.env` ファイルは `.gitignore` に含まれています
- チーム内で共有する際は、`.env.example` を参照して各自で `.env` を作成してください
- 本番環境では、環境変数を安全に管理できるシークレット管理サービスの使用を推奨します

## Azure Speech API の取得方法

1. [Azure Portal](https://portal.azure.com/) にログイン
2. 「Cognitive Services」→「Speech」を作成
3. 「キーとエンドポイント」からキーとリージョンを取得
4. `.env` ファイルに設定

## トラブルシューティング

### ポートが既に使用されている

```bash
# 使用中のポートを確認
sudo lsof -i :3000
sudo lsof -i :8765
sudo lsof -i :3306
```

### データベース接続エラー

- `.env` ファイルの `MYSQL_ROOT_PASSWORD` が正しく設定されているか確認
- データベースコンテナが正常に起動しているか確認: `docker-compose logs db`

### Azure Speech API エラー

- `.env` ファイルの `AZURE_SPEECH_KEY` と `AZURE_SPEECH_REGION` が正しいか確認
- Azureのサブスクリプションが有効か確認

## ログの確認

```bash
# 全サービスのログを表示
docker-compose logs -f

# 特定のサービスのログのみ表示
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db
```

## ライセンス

このプロジェクトは私的利用を目的としています。
