from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

# قاعدة بيانات مؤقتة للمشتركين (سيتم استبدالها بـ SQLite/Postgres لاحقاً)
# المفتاح هو كود التفعيل، والقيمة هي حالة الاشتراك
subscribers_db = {
    "TERS-1234-ABCD": {"status": "active", "owner": "Faisal"},
    "TERS-5678-EFGH": {"status": "expired", "owner": "Test User"}
}

@app.get("/")
def home():
    return {"message": "Ters API is Running Successfully!"}

# "الارتباط" الذي سيطلبه برنامج الـ exe للتحقق من العميل
@app.get("/verify/{license_key}")
def verify_license(license_key: str):
    if license_key in subscribers_db:
        return subscribers_db[license_key]
    else:
        raise HTTPException(status_code=404, detail="License key not found")

# كمدير، يمكنك إضافة مشتركين جدد عبر هذا الرابط
@app.post("/admin/add_subscriber")
def add_subscriber(license_key: str, owner: str):
    subscribers_db[license_key] = {"status": "active", "owner": owner}
    return {"message": f"Subscriber {owner} added successfully"}
