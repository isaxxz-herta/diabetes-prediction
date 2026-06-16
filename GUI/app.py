import customtkinter as ctk
import pandas as pd
import joblib

model = joblib.load("models/champion_model.pkl")

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Diabetes Prediction System")
app.geometry("700x500")

title = ctk.CTkLabel(app, text="Diabetes Prediction Dashboard", font=("Arial", 20))
title.pack(pady=10)

frame = ctk.CTkFrame(app)
frame.pack(pady=10)

age = ctk.CTkEntry(frame, placeholder_text="Age")
age.grid(row=0, column=0, padx=10, pady=10)

bmi = ctk.CTkEntry(frame, placeholder_text="BMI")
bmi.grid(row=0, column=1, padx=10, pady=10)

glucose = ctk.CTkEntry(frame, placeholder_text="Blood Glucose")
glucose.grid(row=1, column=0, padx=10, pady=10)

heart = ctk.CTkEntry(frame, placeholder_text="Heart Disease (0/1)")
heart.grid(row=1, column=1, padx=10, pady=10)

smoking = ctk.CTkEntry(frame, placeholder_text="Smoking History (encoded)")
smoking.grid(row=2, column=0, padx=10, pady=10)

result_label = ctk.CTkLabel(app, text="", font=("Arial", 18))
result_label.pack(pady=20)

def predict():
    x = pd.DataFrame([[
        float(age.get()),
        float(bmi.get()),
        float(glucose.get()),
        float(heart.get()),
        float(smoking.get())
    ]], columns=[
        "age",
        "bmi",
        "blood_glucose_level",
        "heart_disease",
        "smoking_history"
    ])

    prob = model.predict_proba(x)[0][1] * 100

    result_label.configure(text=f"{round(prob, 2)}% chance of diabetes")

btn = ctk.CTkButton(app, text="Predict", command=predict)
btn.pack(pady=10)

app.mainloop()