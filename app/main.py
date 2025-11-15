from fastapi import FastAPI
app = FastAPI()

@app.get("/healthz")
def healthz():
    return {"ok": True}

@app.get("/match")
def match(a: int=1, b: int=2):
    # placeholder for a future image-match score
    return {"score": a*b}