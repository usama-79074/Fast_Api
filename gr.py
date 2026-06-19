from fastapi import APIRouter
from fastapi import FastAPI



router = APIRouter()
app = FastAPI()

#LIKED ROUTER
@router.post("/posts/{post_id}/like")
def like_post(post_id: int):
    return {"message": "Post liked", "post_id": post_id}

# COMMENT ROUTER
@router.post("/posts/{post_id}/comment")
def comment_post(post_id: int, text: str):
    return {
        "message": "Comment added",
        "post_id": post_id,
        "comment": text
    }


#SHARE ROUTER

@router.post("/posts/{post_id}/share")
def share_post(post_id: int):
    return {"message": "Post shared", "post_id": post_id}

# 🔗 Connect router with main app
app.include_router(router, prefix="/api")