from fastapi import APIRouter

router = APIRouter()

@router.get("/auth")
async def auth_test():
    return {"message": "Auth router is working!"}
