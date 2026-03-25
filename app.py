import gradio as gr
import pandas as pd
import numpy as np
import pickle

#load the model

with open(r'E:\maching learning project\water_potability\water_potability.pkl', 'rb') as file:

    model = pickle.load(file)

def predict_potability(ph, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon, Trihalomethanes, Turbidity):
    input_data =pd.DataFrame(
        [[ph, Hardness, Solids, Chloramines, Sulfate, Conductivity, Organic_carbon, Trihalomethanes, Turbidity]],
        columns=["ph", "Hardness", "Solids", "Chloramines", "Sulfate", "Conductivity", "Organic_carbon", "Trihalomethanes", "Turbidity"]
    )
    prediction = model.predict(input_data)
    return "Potable" if prediction[0] == 1 else "Not Potable"
    # return "good"

app=gr.Interface(
    fn=predict_potability,
    inputs=[
        gr.Number(label="pH"),
        gr.Number(label="Hardness"),
        gr.Number(label="Solids"),
        gr.Number(label="Chloramines"),
        gr.Number(label="Sulfate"),
        gr.Number(label="Conductivity"),
        gr.Number(label="Organic Carbon"),
        gr.Number(label="Trihalomethanes"),
        gr.Number(label="Turbidity")
    ],
    outputs="text",
    title="Water Potability Prediction"
)


app.launch(share=True)