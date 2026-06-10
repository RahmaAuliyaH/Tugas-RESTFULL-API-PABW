from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
import requests
import os
from dotenv import load_dotenv
from pydantic import BaseModel

# ===== INIT =====
appjwt = FastAPI(title="FastAPI + Supabase + JWT")
security = HTTPBearer()

# ===== MIDDLEWARE CORS =====
appjwt.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== LOAD ENV =====
load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
TABLE = os.getenv("TABLE")

BASE_URL = f"{SUPABASE_URL}/rest/v1/{TABLE}"

# ===== MODEL =====
class LoginRequest(BaseModel):
    email: str
    password: str

class Mahasiswa(BaseModel):
    nama: str
    nim: str
    jurusan: str


# ===== HELPER =====
def safe_json(response):
    try:
        if response.text and response.text.strip():
            return response.json()
        return {"message": "success"}
    except:
        return {"raw": response.text}


# ===== FUNGSI VERIFIKASI JWT (FRONTEND KE BACKEND) =====
def verify_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    url = f"{SUPABASE_URL}/auth/v1/user"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {token}"
    }
    
    r = requests.get(url, headers=headers)
    if r.status_code != 200:
        raise HTTPException(status_code=401, detail="Sesi JWT tidak valid atau kadaluwarsa")
        
    return token


# ===== ROUTE LOGIN =====
@appjwt.post("/login")
def login(payload: LoginRequest):
    url = f"{SUPABASE_URL}/auth/v1/token?grant_type=password"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "email": payload.email,
        "password": payload.password
    }
    
    r = requests.post(url, headers=headers, json=data)
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail="Email atau password Anda keliru")
        
    res_data = r.json()
    return {"access_token": res_data.get("access_token")}


# ===== ROUTE GET DATA =====
@appjwt.get("/mahasiswa")
def get_data(token=Depends(verify_token)):
    # Menggunakan SUPABASE_KEY untuk otentikasi ke REST Supabase agar data bisa ditarik/masuk
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json"
    }
    
    r = requests.get(BASE_URL, headers=headers)
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
        
    return safe_json(r)


# ===== ROUTE INSERT DATA =====
@appjwt.post("/mahasiswa")
def create_data(data: Mahasiswa, token=Depends(verify_token)):
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }
    
    r = requests.post(BASE_URL, headers=headers, json=data.dict())
    if r.status_code not in [200, 201]:
        raise HTTPException(status_code=r.status_code, detail=r.text)
        
    return safe_json(r)


# ===== ROUTE UPDATE =====
@appjwt.put("/mahasiswa/{id}")
def update_data(id: str, data: Mahasiswa, token=Depends(verify_token)):
    url = f"{BASE_URL}?id=eq.{id}"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json",
        "Prefer": "return=representation"
    }
    
    r = requests.patch(url, headers=headers, json=data.dict())
    if r.status_code != 200:
        raise HTTPException(status_code=r.status_code, detail=r.text)
        
    return safe_json(r)


# ===== ROUTE DELETE =====
@appjwt.delete("/mahasiswa/{id}")
def delete_data(id: str, token=Depends(verify_token)):
    url = f"{BASE_URL}?id=eq.{id}"
    
    headers = {
        "apikey": SUPABASE_KEY,
        "Authorization": f"Bearer {SUPABASE_KEY}",
        "Content-Type": "application/json"
    }
    
    r = requests.delete(url, headers=headers)
    if r.status_code not in [200, 204]:
        raise HTTPException(status_code=r.status_code, detail=r.text)
        
    return {"message": "Data berhasil dihapus"}