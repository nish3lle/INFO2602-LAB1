from fastapi import FastAPI
import json

app = FastAPI()

with open('./data.json') as f:
    data = json.load(f)


@app.get('/students')
async def get_students(pref: str = None):
    if pref:
        filtered_students = []
        for student in data:
            if student['pref'] == pref:  
                filtered_students.append(student)
        return filtered_students

    return data

@app.get('/students/{id}')
async def get_student(id: int):
    for student in data:
        if student['id'] == id:
            return student

    return {"error": "Student not found"}

@app.get('/stats')
async def get_stats():
    pref_count = {}
    programme_count = {}

    for student in data:
        # Count meal preferences
        pref = student['pref']
        if pref in pref_count:
            pref_count[pref] += 1
        else:
            pref_count[pref] = 1

        # Count programmes
        programme = student['programme']
        if programme in programme_count:
            programme_count[programme] += 1
        else:
            programme_count[programme] = 1

    return {
        "meal_preferences": pref_count,
        "programmes": programme_count
    }

@app.get('/add/{a}/{b}')
async def add(a: float, b: float):
    return {"result": a + b}


@app.get('/subtract/{a}/{b}')
async def subtract(a: float, b: float):
    return {"result": a - b}


@app.get('/multiply/{a}/{b}')
async def multiply(a: float, b: float):
    return {"result": a * b}


@app.get('/divide/{a}/{b}')
async def divide(a: float, b: float):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}
