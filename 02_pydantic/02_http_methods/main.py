from fastapi import FastAPI, HTTPException
from schemas import TaskCreate, TaskResponse, TaskUpdate

app = FastAPI()

tasks = [
    {"id": 1, "title": "Estudar Python", "completed": False},
    {"id": 2, "title": "Estudar FastAPI", "completed": False},
]


@app.get("/tasks")
def list_tasks():
    return tasks


@app.get("/tasks/{task_id}")
def search_task(task_id: int):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task


@app.post("/tasks", response_model=TaskResponse)
def create_task(task: TaskCreate):
    # maior: int = 0
    # for t in tasks:
    # maior = max(maior, int(t["id"]))
    maior = int(tasks[-1]["id"])
    last_id = maior + 1
    # tasks.append({"id": last_id, "title": task.title, "completed": task.completed})
    tasks.append({"id": last_id, **task.model_dump()})

    # return {"id": last_id, "title": task.title, "completed": task.completed}
    return tasks[-1]


@app.put("/tasks/{task_id}", response_model=TaskResponse)
def sub_task(task_id: int, values: TaskCreate):
    # keys_values = set(values.model_dump().keys())
    # keys_tasks = {"title", "completed"}
    #
    # if not keys_values == keys_tasks:
    #     raise HTTPException(status_code=400, detail="Chaves inconsistentes")

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            # for key in values:
            #     if key == "id":
            #         raise HTTPException(status_code=400, detail="Chave não permitida")

            tasks[i] = {"id": task_id, **values.model_dump()}

            return tasks[i]

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")


@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_partial_task(task_id: int, values: TaskUpdate):
    # keys_values = set(values.keys())
    # keys_tasks = {"title", "completed"}
    # if not keys_values <= keys_tasks or not keys_values:
    #     raise HTTPException(status_code=400, detail="Chaves inconsistentes")
    # values.model_fields_set()
    if not values.model_dump(exclude_unset=True):
        raise HTTPException(status_code=400, detail="Chaves inconsistentes")

    for task in tasks:
        if task["id"] == task_id:
            # for key, value in values.model_dump(exclude_unset=True).items():
            for key in values.model_fields_set:
                task[key] = values.model_dump(exclude_unset=True)[key]
                # if value is not None:
                #     task[key] = value

            return task

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            return tasks
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")
