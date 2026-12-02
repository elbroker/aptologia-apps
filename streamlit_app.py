# Hub de datos abiertos de Aptología para Streamlit Community Cloud y Posit Connect Cloud.
import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Datos abiertos de Aptología", page_icon="🏠", layout="wide")
CAT = Path(__file__).parent / "data" / "catalogo.csv"
df = pd.read_csv(CAT)

st.title("Datos abiertos de Aptología")
st.markdown(
    "Datasets abiertos de vivienda en Colombia ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)), "
    "publicados por [Aptología](https://www.aptologia.com). "
    "Cada fila enlaza a su **página exacta** en aptologia.com. "
    "Metodología: [aptologia.com/datos/metodologia](https://www.aptologia.com/datos/metodologia)."
)
q = st.text_input("Buscar por título, slug o ciudad")
view = df.copy()
if q:
    mask = view.apply(lambda r: q.lower() in " ".join(map(str, r.values)).lower(), axis=1)
    view = view[mask]
st.caption(f"{len(view)} de {len(df)} datasets")
# clickable links
show = view[["slug", "title_es", "url", "spatial", "temporal", "nfiles", "nrows"]].copy()
st.dataframe(
    show,
    hide_index=True,
    use_container_width=True,
    column_config={
        "url": st.column_config.LinkColumn("Página en aptologia.com"),
        "nrows": st.column_config.NumberColumn("Filas", format="%d"),
        "nfiles": st.column_config.NumberColumn("Archivos", format="%d"),
    },
)
st.markdown("Contacto: mauro@aptologia.com · [aptologia.com/datos](https://www.aptologia.com/datos)")
