from fastapi import FastAPI

from routers import words

app = FastAPI(
    title="LexiLearn API",
    description="French Word Intelligence API",
    version="1.0.0"
)
app.include_router(words.router)
@app.get("/")
def root():
    return{'message': 'bonjour!'}