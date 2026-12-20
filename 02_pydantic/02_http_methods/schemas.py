from pydantic import BaseModel, ConfigDict


class TaskCreate(BaseModel):
    title: str
    completed: bool = False

    model_config = ConfigDict(str_max_length=20)


class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool


class TaskUpdate(BaseModel):
    title: str | None = None
    completed: bool | None = None


if __name__ == "__main__":
    # task = TaskCreate(title="estudar")
    # task2 = TaskCreate(title="estudar", completed=True)
    # task3 = TaskCreate(title=123, completed=True)
    # task4 = TaskCreate(title="estudar", completed="banana")
    # task5 = TaskCreate(title="estudarrrrrrrrrrrrrrr")
    # task6 = TaskCreate(title="estudar", completed=True, priority="high")

    # print(task)
    # print(task2)
    # print(task3)
    # print(task4)
    # print(task5)
    # print(task6)
    tu1 = TaskUpdate(title="Estudar FastAPI", completed=None)
    tu2 = TaskUpdate(title="Estudar FastAPI")
    print(tu1.model_dump(exclude_unset=True))
    print(tu2.model_dump(exclude_unset=True))
