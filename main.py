from fastapi import FastAPI
import json



app = FastAPI()




#adding helper function for loading json file
def load_data():
    with open("patients.json" , 'r') as f: #r for read mode
        data = json.load(f)
    return data





@app.get("/")
def hello():
    return {"message": "Patients Management System API"}


@app.get("/about")
def about():
    return {"message": "DE DARU DE DARU , SABRE BARAS KE BAD MILI HAI YE DARU , DE DARU DE DARU"}



@app.get("/view")
def view():
    data = load_data()
    return data



@app.get("/patient/{patient_id}")
def view_patient(patient_id : str) :
    # load all data
    data = load_data()
    if patient_id in data :
        return data[patient_id]
    return {"error" : "patient NOT FOUND"}


