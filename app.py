import streamlit as st  
import pandas as pd 

st.title("Mi primera APP de ventas en docker")

# Carga de datos
df = pd.read_csv("data.csv")

st.write("📊 Visualización de datos")
st.dataframe(df)

# Gráfico de barras
st.write("📈 Ventas por producto")
st.bar_chart(df.set_index('producto')['ventas'])


#Lo que queremos es que este aplicativo corra a traves de un contenedor