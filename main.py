from fastapi import FastAPI, Depends, HTTPException

app = FastAPI()

async def get_limit(limit: int = 10):
    if limit >= 10:
        return limit
    raise HTTPException(status_code=400, detail="Limit must be greater than or equal then 10")


@app.get("/messages")
async def all_messages(limit: int = Depends(get_limit), page: int = 1):
    return {"messages": [{"limit": limit, "page": page}]}


@app.get("/comments")
async def all_comments(limit: int = 10, page: int = 1):
    return {"comments": [{"limit": limit, "page": page}]}

@app.get("/comments/{comment_id}")
async def get_comment(comment_id: int) -> dict:
    return {"comment": comment_id}


#123