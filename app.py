import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Título
st.title("🎤 Ariana Grande — Streams no Spotify")

# Lê o CSV
df = pd.read_csv("ariana_grande_spotify.csv")

# Sidebar para filtrar por álbum
albums = ["Todos"] + sorted(df["album"].unique().tolist())
album_escolhido = st.sidebar.selectbox("Filtrar por álbum:", albums)

if album_escolhido != "Todos":
    df_filtrado = df[df["album"] == album_escolhido]
else:
    df_filtrado = df

# Top N músicas
top_n = st.sidebar.slider("Quantas músicas mostrar:", 5, 30, 15)
df_top = df_filtrado.nlargest(top_n, "streams_milhoes")

# Gráfico de barras horizontais
st.subheader(f"Top {top_n} músicas mais streamadas")
fig, ax = plt.subplots(figsize=(10, top_n * 0.5))
ax.barh(df_top["musica"], df_top["streams_milhoes"], color="violet")
ax.set_xlabel("Streams (milhões)")
ax.invert_yaxis()
st.pyplot(fig)

# Tabela
st.subheader("Dados completos")
st.dataframe(df_filtrado)
