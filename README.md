# FastAPI + Supabase 數字記錄系統

這是一個可部署至 Render 的簡單 Web 應用程式，使用 Python (FastAPI) 與 Supabase。

## 功能特點
- **使用者輸入頁**: `index.html` (路徑 `/`)，輸入數字並儲存。
- **管理員頁面**: `admin.html` (路徑 `/admin`)，即時顯示最新資料。
- **即時更新**: 整合 Supabase Realtime，新資料寫入時無須重新整理即可顯示。
- **危險警示**: 當數值 >= 55 時，背景標示為紅色「危險」。

---

## 本機執行步驟

1. **安裝依賴**:
   ```bash
   pip install -r requirements.txt
   ```

2. **設定環境變數**:
   複製 `.env.example` 命名為 `.env`，並填入你的 Supabase 資訊：
   - `SUPABASE_URL`
   - `SUPABASE_ANON_KEY`
   - `SUPABASE_SERVICE_ROLE_KEY`

3. **啟動伺服器**:
   ```bash
   uvicorn app.main:app --reload
   ```
   瀏覽器開啟 `http://127.0.0.1:8000`。

---

## Supabase 設定步驟

1. **建立資料表**:
   在 Supabase Dashbaord 的 SQL Editor 貼上 `sql/init.sql` 的內容並執行。
2. **啟用 Realtime**:
   前往 **Database** -> **Replication** -> **supabase_realtime**，勾選 `numbers` 資料表的 `Source` 切換開關以啟用即時推送。
3. **RLS 設定**:
   `sql/init.sql` 已包含基本 RLS 設定，確保 `anon` 角色可以讀取、後端可以寫入。

---

## Render 部署步驟

1. 將專案推送到 GitHub。
2. 在 Render 建立 **Blueprint Service**，選擇此專案。
3. Render 會自動根據 `render.yaml` 進行設定。
4. **填寫環境變數**: 在 Render 控制台設定上述提到的三個 Supabase 金鑰。

---

## 專案結構
```text
├── app/
│   ├── main.py          # 後端邏輯
│   ├── supabase_client.py # 連線設定
│   └── templates/       # 網頁模板
├── static/              # CSS 樣式
├── sql/                 # 資料庫指令
├── .env.example
├── requirements.txt
├── render.yaml
└── README.md
```
