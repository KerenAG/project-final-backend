from fastapi import APIRouter

router = APIRouter()

@router.get("/auth")
def auth_status():
    return {
        "status": "ok",
        "message": "Auth module activo (fase 1)"
    }