from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="LAB 1")
store: dict[str, object] = {} 

class PutRequest(BaseModel):
    key: str
    value: object

@app.put("/put")
def put_item(req: PutRequest):
    store[req.key] = req.value
    return {"status": "ok", "key": req.key}

@app.get("/get")
def get_item(key: str):
    if key not in store:
        raise HTTPException(status_code=404, detail="Key not found")
    return {"key": key, "value": store[key]}
