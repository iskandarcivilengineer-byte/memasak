import streamlit as st
import pandas as pd
import numpy as np
import pickle

# Load all files

with open('model_xgb.pkl', 'rb') as file_1:
  model_xgb = pickle.load(file_1)

def run():
    st.write('Input kondisi anda untuk memprediksi apakah mengidap penyakit jantung (sebagai diagnosis awal)')
    with st.form('KRITERIA PASIEN'):
      age = st.number_input('Umur: ', min_value = 0, max_value = 120, value = 50)
      sex = st.selectbox('Sex (0:female, 1: male): ', (0, 1))
      chest_pain_nom = st.selectbox('Chest pain (0: typical angina, 1: atypical angina, 2: non- anginal pain, 3: asymptomatic): ', (0,1,2,3))
      blood_pressure=st.number_input('Blood Pressure: ', min_value=50, max_value=300, value=120)
      cholesterol=st.number_input('Kolesterol: ', min_value=50, max_value=800, value=240)
      blood_sugar_nom=st.selectbox('Blood sugar (0: > 120 mg/dl, 1: <= 120 mg/dl): ', (0,1))
      electrocardiogram_nom=st.selectbox('Electrocardiogram (0: normal, 1: having ST-T wave abnormality, 2: showing probable or definite left ventricular hypertrophyby Estes Criteria): ', (0,1,2))
      max_heart_rate=st.number_input('Max heart rate: ', min_value=50, max_value=300, value=160)
      angina_nom=st.selectbox('Angina induced by exercise (0: no, 1: yes): ', (0,1))
      st_depression=st.number_input('Exercise induced ST-depression in relative with the state of rest: ', min_value=0, max_value=10, value=1)
      st_segment_nom=st.selectbox('ST segment measured in terms of slope during peak exercise (0 : up sloping, 1: flat, 2: down sloping): ', (0,1,2))
      major_vessel_nom=st.selectbox('The number of major vessels (0-3): ', (0,1,2,3))
      blood_disorder_nom=st.selectbox('A blood disorder called thalassemia (1: normal blood flow 2: fixed defect (no blood flow in some part of the heart) 3: reversible defect (a blood flow is observed but it is not normal): ', (1,2,3))

      submit = st.form_submit_button('Predict')

    # Create a new data
    # Use all columns not just the results of feature selection

    data_inf = {
    'age':age,
    'sex':sex,
    'chest_pain_nom':chest_pain_nom,
    'blood_pressure':blood_pressure,
    'cholesterol':cholesterol,
    'blood_sugar_nom':blood_sugar_nom,
    'electrocardiogram_nom':electrocardiogram_nom,
    'max_heart_rate':max_heart_rate,
    'angina_nom':angina_nom,
    'st_depression':st_depression,
    'st_segment_nom':st_segment_nom,
    'major_vessel_nom':major_vessel_nom,
    'blood_disorder_nom':blood_disorder_nom,
}
    data_inf = pd.DataFrame([data_inf])
    st.dataframe(data_inf)

    if submit:

        '''merubah threshold menjadi 0.20, lalu melakukan predict probability, jika hasilnya melewati threshold, value positif (1)'''
        # note: threshold terbaik didapat dari trial and error
        y_pred_inf = (model_xgb.predict_proba(data_inf)[:,1] >= 0.20).astype(int)
        st.write('## Suffer from heart disease (0: no, 1: yes), RESULT: ', str(int(y_pred_inf[0])))


if __name__ ==  "__main__":
  run()