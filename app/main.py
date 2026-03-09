from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import os
from .supabase_client import get_supabase

app = FastAPI(title="Number Logger App")

# 取得 Supabase 客戶端
supabase = get_supabase()

# 設定靜態檔案與模板
# 確保目錄存在
os.makedirs("static/css", exist_ok=True)
os.makedirs("app/templates", exist_ok=True)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="app/templates")

class NumberInput(BaseModel):
    value: int

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/admin", response_class=HTMLResponse)
async def admin_page(request: Request):
    # 傳遞 Supabase 公開 Key 給前端，用於 Realtime 訂閱
    return templates.TemplateResponse("admin.html", {
        "request": request,
        "supabase_url": os.getenv("SUPABASE_URL"),
        "supabase_anon_key": os.getenv("SUPABASE_ANON_KEY")
    })

@app.post("/api/numbers")
async def create_number(data: NumberInput):
    if not supabase:
        raise HTTPException(status_code=503, detail="Supabase client not initialized. Please check your .env file.")
    try:
        response = supabase.table("numbers").insert({"value": data.value}).execute()
        return {"status": "success", "data": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/numbers")
async def get_numbers():
    if not supabase:
        # 回傳空資料或提示，以便前端渲染
        return []
    try:
        response = supabase.table("numbers").select("*").order("created_at", desc=True).limit(50).execute()
        return response.data
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
