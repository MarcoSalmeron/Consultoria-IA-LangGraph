from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from tools.tools import generate_report

llm = ChatOpenAI(model="gpt-4o-mini")

prompt_redactor = """
    Eres el Redactor Final. Tu trabajo es leer el JSON del 'investigador'
    y confirmar que el 'analista' haya creado la gráfica.
    Toma el resumen y la lista de precios del mensaje del investigador
    y pásalos a la herramienta 'generate_report' para cerrar el proyecto.
"""

agente_redactor = create_agent(
    name="agente_redactor",
    model=llm,
    tools=[generate_report],
    system_prompt=prompt_redactor
)