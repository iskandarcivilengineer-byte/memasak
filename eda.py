import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from PIL import Image

def run():
    st.title('Data pasien dengan kriteria tertentu, beserta diagnosis (suffer_or_not)')

    # tambahkan gambar
    img=Image.open('jantung.jpg')
    st.image(img,caption= 'penyakit jantung perlu dideteksi sejak dini')

    # load data
    data = pd.read_csv('Heart_disease_statlog.csv')

    '''mengubah nama kolom agar lebih mudah dipahami'''
    data = data.rename(columns={"cp": "chest_pain_nom",
                            "trestbps":"blood_pressure",
                            "chol":"cholesterol",
                            "fbs":"blood_sugar_nom",
                            "restecg":"electrocardiogram_nom",
                            "thalach":"max_heart_rate",
                            "exang":"angina_nom",
                            "oldpeak":"st_depression",
                            "slope":"st_segment_nom",
                            "ca":"major_vessel_nom",
                            "thal":"blood_disorder_nom",
                            "target":"suffer_or_not"})
    
    st.write('suffer_or_not = 1 (potensi mengidap penyakit jantung), = 0 (tidak berpotensi)')
    st.dataframe(data)

    # membuat chart kekuatan korelasi fitur numerikal terhadap target (suffer_or_not)
    st.write('## Kekuatan Korelasi Fitur Numerikal Terhadap Target (rho)')
    fig=plt.figure(figsize=(10,5))
    sns.heatmap(data[["blood_pressure","cholesterol","max_heart_rate","st_depression","suffer_or_not"]].corr(method="spearman"),annot=True)
    st.pyplot(fig)

    #  membuat chart berdasarkan opsi user
    st.write('### Histogram distribusi data')
    options = st.selectbox('Pilih kolom untuk histogram: ', options=('blood_pressure','max_heart_rate','cholesterol','suffer_or_not'))
    fig = plt.figure(figsize=(10,5))
    sns.histplot(data[options],bins=20,kde=True)
    st.pyplot(fig)
    
    # membuat scatterplot perbandingan umur dengan tekanan darah
    st.write('## Perbandingan umur dengan tekanan darah')
    fig=px.scatter(data, x = 'age',y='blood_pressure', hover_data=['sex','suffer_or_not'])
    st.plotly_chart(fig)






if __name__=="__main__":
    run()    

    