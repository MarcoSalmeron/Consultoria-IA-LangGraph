from langchain_tavily import TavilySearch
from langchain.tools import tool
import pandas as pd
from matplotlib import pyplot as plt
from datetime import datetime, timezone
from dotenv import load_dotenv
from fpdf import FPDF
import os 

load_dotenv(override=True)

tavily = TavilySearch(max_results=3)

@tool
def deep_research(query: str) -> str:
    """Herramienta para investigacion profunda acerca del tema que pida el usuario"""
    print(f'Investigacion profundida: {query}')
    return tavily.invoke({"query": query})

@tool
def save_chart(datos_vehiculos: list):
    """Genera y guarda una gráfica basada en los datos proporcionados."""
    df = pd.DataFrame(datos_vehiculos)
    print(f'DataFrame: {df}')
    plt.figure(figsize=(10, 6))
    plt.bar(df["modelo"], df["precio"], color='teal')
    plt.title("Precios de EVs en México")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"grafica_Agencia_IA{timestamp}.png"
    plt.savefig(nombre_archivo)
    plt.close()
    return nombre_archivo

@tool
def generate_report(titulo: str, resumen_mercado: str, lista_modelos_precios: list, ruta_grafica: str):
    """
    Crea el PDF final consolidando la investigación y la gráfica.
    'lista_modelos_precios' debe ser una lista de strings con formato 'Modelo: Precio'.
    """
    pdf = FPDF()
    pdf.add_page()

    # 1. Encabezado
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, titulo, ln=True, align='C')
    pdf.ln(10)

    # 2. Cuerpo del reporte (Datos del Investigador)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 10, txt=f"Análisis de Mercado:\n{resumen_mercado}")
    pdf.ln(5)

    for item in lista_modelos_precios:
        pdf.cell(0, 10, txt=f"- {item}", ln=True)

    # 3. Inserción de la Gráfica
    #ruta_grafica = "grafica_ev.png"
    os.makedirs(ruta_grafica, exist_ok=True)
    if os.path.exists(ruta_grafica):
        pdf.ln(10)
        pdf.image(ruta_grafica, x=10, w=180)
    else:
        pdf.cell(0, 10, txt="(Gráfica no disponible en esta versión)", ln=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_archivo = f"Reporte_Agencia_IA{timestamp}.pdf"
    pdf.output(nombre_archivo)

    return f"Éxito: Reporte guardado como {nombre_archivo}. Proceso finalizado."