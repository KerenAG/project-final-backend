from fastapi import APIRouter

router = APIRouter()

@router.get("/projects")
def get_projects():
    return {
        "status": "ok",
        "data": [],
        "message": "Lista de proyectos (fase 1 - mock data)"
    }