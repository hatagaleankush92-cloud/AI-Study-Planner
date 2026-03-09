import streamlit as st
import pandas as pd

from utils.data_loader import load_student_data
from scheduler.study_scheduler import generate_schedule
from models.score_predictor import train_model, predict_score

st.title("AI Study Planner for Students")

data = load_student_data("data/student_data.csv")

st.subheader("Student Data")
st.dataframe(data)

schedule = generate_schedule(data)

schedule_df = pd.DataFrame(schedule)

st.subheader("Generated Study Schedule")
st.dataframe(schedule_df)

st.subheader("Predict Exam Score")

study_hours = st.slider("Hours studied per day", 1, 10)

model = train_model(data)

predicted = predict_score(model, study_hours)

st.write("Predicted Score:", round(predicted, 2))