from fastapi import FastAPI, Depends

app = FastAPI()


@app.get("/messages")
async def all_messages(limit: int = 10, page: int = 1):
    return {"messages": [{"limit": limit, "page": page}]}


@app.get("/comments")
async def all_comments(limit: int = 10, page: int = 1):
    return {"comments": [{"limit": limit, "page": page}]}

@app.get("/comments/{comment_id}")
async def get_comment(comment_id: int) -> dict:
    return {"comment": comment_id}


#123