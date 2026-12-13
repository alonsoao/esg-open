import pandas as pd
import streamlit as st
from pathlib import Path

st.set_page_config(page_title="ESG Open", layout="wide")
st.title("ESG Open: emisiones y alineamiento S1/S2")
st.warning("Prototipo. Los factores de emisión son de ejemplo: sustitúyelos por factores oficiales verificados.")

# Factores de ejemplo (kg CO2e por unidad). Sustituir por factores oficiales vigentes.
FACTORES = {
    "Gasóleo (litro)": 2.68,
    "Gas natural (kWh)": 0.18,
    "Electricidad de la red (kWh)": 0.20,
}
ALCANCE = {
    "Gasóleo (litro)": "1",
    "Gas natural (kWh)": "1",
    "Electricidad de la red (kWh)": "2",
}

st.header("1. Registrar consumos")
col1, col2 = st.columns(2)
with col1:
    fuente = st.selectbox("Tipo de consumo", list(FACTORES.keys()))
with col2:
    cantidad = st.number_input("Cantidad consumida", min_value=0.0, value=0.0, step=1.0)

if "registros" not in st.session_state:
    st.session_state.registros = []

if st.button("Añadir consumo"):
    st.session_state.registros.append({
        "consumo": fuente,
        "alcance": ALCANCE[fuente],
        "cantidad": cantidad,
        "kgCO2e": round(cantidad * FACTORES[fuente], 2),
    })

df = pd.DataFrame(st.session_state.registros)
if df.empty:
    st.info("Aún no hay consumos registrados.")
else:
    st.header("2. Emisiones por alcance")
    resumen = df.groupby("alcance")["kgCO2e"].sum().reset_index()
    st.dataframe(df, use_container_width=True)
    st.bar_chart(resumen, x="alcance", y="kgCO2e")
    st.metric("Total alcance 1 y 2 (tCO2e)", round(df["kgCO2e"].sum() / 1000, 3))

st.header("3. Alineamiento con requisitos S1 y S2")
ruta = Path(__file__).resolve().parent.parent / "data" / "requisitos_s1_s2.csv"
req = pd.read_csv(ruta)
st.caption("Marca el estado de cada requisito según tu avance real.")
editado = st.data_editor(
    req[["estado_ejemplo"]].rename(columns={"estado_ejemplo": "estado"}),
    column_config={"estado": st.column_config.SelectboxColumn(options=["pendiente", "en curso", "completo", "calculable"])},
    use_container_width=True,
    key="estados",
)
req["estado"] = editado["estado"]
hechos = req["estado"].isin(["completo", "calculable"]).sum()
st.progress(hechos / len(req), text=f"{hechos} de {len(req)} requisitos cubiertos")
for (norma, pilar), grupo in req.groupby(["norma", "pilar"]):
    st.write(f"**{norma} · {pilar}**: {len(grupo)} requisitos")
