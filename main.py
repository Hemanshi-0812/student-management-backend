from fastapi import FastAPI
import psycopg2

app = FastAPI()

connection = psycopg2.connect(
    host = 'localhost',
    port = '5432',
    database = 'postgres',
    user = 'postgres',
    password = 'hemanshi'
)

#Get All Students
@app.get('/students')
def get_all_students():
    cursor = connection.cursor()
    cursor.execute('SELECT *FROM students')
    rows = cursor.fetchall()
    print(rows) 
    result = []                                 # [(102, 'Vishvash', 'AI'), (101, 'Petrik Jne', 'React')]
    for row in rows:                            # row --> tuple  & rows --> list
        result.append({
            'id': row[0],
            'name': row[1],
            'course': row[2]
        })
    return result

