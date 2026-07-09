from fastapi import FastAPI, Query, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
import json
import os

app = FastAPI(title="Analytic Scale - Profile Core Engine")

# Permite que o Front-end consuma a API localmente sem travar no CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MOCK_DATA_PATH = "profiles.json"

def calculate_age(birth_date_str: str) -> int:
    try:
        birth_date = datetime.strptime(birth_date_str.split("T")[0], "%Y-%m-%d")
        today = datetime.today()
        return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    except Exception:
        return 0

def load_profiles():
    if not os.path.exists(MOCK_DATA_PATH):
        return []
    
    with open(MOCK_DATA_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)
        
    profiles = data.get("data", {}).get("results", []) if "data" in data else data
    
    if profiles and "user" in profiles[0]:
         profiles = [p["user"] for p in profiles]
    
    for profile in profiles:
        if "birth_date" in profile:
            profile["calculated_age"] = calculate_age(profile["birth_date"])
    return profiles

@app.get("/")
def serve_frontend():
    return FileResponse("frontend/index.html")

@app.get("/api/profiles")
def get_profiles(user_tier: str = Query("free", description="Nível de acesso: free ou premium")):
    raw_profiles = load_profiles()
    processed_profiles = []
    
    for p in raw_profiles:
        profile_schema = {
            "id": p.get("_id") or p.get("id"),
            "name": f"User_{p.get('name_length', 5)}", 
            "age": p.get("calculated_age", 0),
            "descriptors": p.get("selected_descriptors", []),
            "bio": p.get("bio", "Descrição do perfil não disponível no momento.")
        }
        
        if user_tier.lower() == "premium":
            profile_schema["photos"] = p.get("photos", [])
            profile_schema["blur_active"] = False
        else:
            original_photos = p.get("photos", [])
            profile_schema["photos"] = [
                {
                    "id": photo.get("id"),
                    "url": "https://images.unsplash.com/photo-1557683316-973673baf926?q=80&w=500"
                } for photo in original_photos
            ]
            profile_schema["blur_active"] = False
            if profile_schema["bio"] and len(profile_schema["bio"]) > 0:
                profile_schema["bio"] = profile_schema["bio"][:30] + "... [Conteúdo Oculto para Usuários Free]"
                
        processed_profiles.append(profile_schema)
        
    return {"status": "success", "tier_executed": user_tier, "count": len(processed_profiles), "data": processed_profiles}
