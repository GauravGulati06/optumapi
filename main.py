from fastapi import FastAPI
import pandas as pd
app = FastAPI()

df = pd.read_csv("data.csv")
print(df.head())
@app.get("/summary")
async def get_summary():

    patient_totals = df.groupby("patient_name")["amount"].sum()


    res = patient_totals.to_dict()
    return res