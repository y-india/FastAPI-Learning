from fastapi import FastAPI
import json
from fastapi import Path , HTTPException , Query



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
def view_patient(patient_id: str = Path(..., description="Patient ID", example="P001")): # using path parameter
    data = load_data()

    for p in data:
        if p.get("patient_id") == patient_id:
            return p
# using HTTPException
    raise HTTPException(status_code=404, detail="Patient not found")







# query params 
from fastapi import FastAPI, Query, HTTPException

@app.get("/sort")
def sort_patient(
    sort_by: str = Query(..., description="Sort on the basis of height, weight, or bmi"),
    order: str = Query(..., description="asc or desc")
):
    valid_sort_by = ['height', 'weight', 'bmi']
    if sort_by not in valid_sort_by:
        raise HTTPException(status_code=400, detail="Invalid sort_by parameter")
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail="Invalid order parameter")
    
    data = load_data()

    reverse_order = True if order == 'desc' else False
    sorted_data = sorted(data, key=lambda x: x[sort_by], reverse=reverse_order)

    return sorted_data





