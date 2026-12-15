import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from PIL import Image

def run():
    st.title('PREDIKSI POTENSI PENYAKIT JANTUNG')

    # tambahkan gambar
    img=Image.open('jantung.jpg')
    st.image(img,caption= 'penyakit jantung perlu diwaspadai sejak dini')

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

    st.dataframe(data)

    # plot attacking workrate pake barchart
    # st.write('## Plot Attacking Work Rate')
    st.write('## Plot Korelasi Fitur Numerikal Terhadap Target')
    fig=plt.figure(figsize=(10,5))
    # sns.countplot(x='AttackingWorkRate', data=data)
    sns.heatmap(data[["blood_pressure","cholesterol","max_heart_rate","st_depression","suffer_or_not"]].corr(method="spearman"),annot=True)
    st.pyplot(fig)

    #  membuat chart berdasarkan opsi user
    st.write('### Histogram berdasarkan input user')
    # options = st.selectbox('Pilih kolom untuk histogram: ', options=('Age','Overall'))
    options = st.selectbox('Pilih kolom untuk histogram: ', options=('cholesterol','suffer_or_not'))
    fig = plt.figure(figsize=(10,5))
    sns.histplot(data[options],bins=20,kde=True)
    st.pyplot(fig)
    
    # pake plotly
    st.write('## Scatter Plot dengan plotly')
    fig=px.scatter(data, x = 'age',y='suffer_or_not', hover_data=['sex','age'])
    st.plotly_chart(fig)






if __name__=="__main__":
    run()    

    