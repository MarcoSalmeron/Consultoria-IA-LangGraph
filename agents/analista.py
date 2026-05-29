from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

from tools.tools import save_chart

llm = ChatOpenAI(model="gpt-4o-mini")

prompt_analista = """
    Eres un experto en análisis de datos. Genera gráficos y análisis basados en los datos proporcionados y devuelve el nombre del archivo de la gráfica.
"""

agente_analista = create_agent(
    name="agente_analista",
    model=llm,
    tools=[save_chart],
    system_prompt=prompt_analista
)