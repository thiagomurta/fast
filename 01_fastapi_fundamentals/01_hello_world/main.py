from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Bem-vindo à minha API!"}


@app.get("/hello")
def read_hello():
    return "Hello, World!"


@app.get("/about", summary="Informações sobre a  API", description="Descrição da API")
def read_about():
    return "My name is Thiago and it is a just hello world message!"
