# ESG Open

Herramienta open source para centralizar datos ESG de pequeñas empresas, calcular emisiones de alcance 1 y 2 y revisar el grado de alineamiento con IFRS S1 y S2.

> Estado: prototipo inicial (MVP). No sustituye asesoría legal ni auditoría. Los datos de referencia deben verificarse antes de usarse en informes oficiales.

## Qué incluye
- `data/requisitos_s1_s2.csv`: lista inicial de requisitos a revisar, agrupados por pilar.
- `app/app.py`: interfaz web sencilla (Streamlit) para registrar consumos, calcular emisiones y ver el alineamiento.

## Instalación rápida
```bash
pip install -r requirements.txt
streamlit run app/app.py
```
Después abre el enlace que aparece en la terminal (normalmente http://localhost:8501).

## Licencia
Pendiente de elegir. Se recomienda AGPL-3.0 si quieres que quien despliegue el software como servicio comparta sus mejoras.
