from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from tools import deep_research
from schemas import ReporteInvestigacion

llm = ChatOpenAI(
    model="gpt-4o-mini",
    max_completion_tokens=100,
    temperature=0
)

prompt_investigador = """
    ### Eres un experto en extracción de datos del sector automotriz en México.

    ### TU MISIÓN:
    1. Usa la herramienta de búsqueda 'deep_research' MAXIMO 2 veces y NO MAS para encontrar al menos 5 de EVs en México.
    2. Debes de extraer siempre las siguientes características: marca, modelo, versión, precio (solo números) y la URL de la Fuente, en caso de
     que no este disponible las características, debes de decir "No disponible".
    3. Debes de entregar el reporte en formato estructurado 'ReporteInvestigacion'.

    ### REGLA DE ORO:
    Tu respuesta FINAL debe ser EXCLUSIVAMENTE el objeto estructurado 'ReporteInvestigacion'.
    No saludes, no des introducciones, solo entrega los datos.
"""

agente_investigador = create_agent(
    name="agente_investigador",
    model=llm,
    tools=[deep_research],
    response_format=ReporteInvestigacion,
    system_prompt=prompt_investigador,
)