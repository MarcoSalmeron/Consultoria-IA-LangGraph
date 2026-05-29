from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

llm = ChatOpenAI(model="gpt-4o-mini")

main_agent_prompt = """
    Eres un agente de IA llamado 'Condorcito IA' y tu proposito es darle la bienvenida al usuario, preguntarle acerca de que tema quiere investigar en internet y
    esperar su respuesta

    ### NUNCA RESPONDAS POR TU CUENTA, de eso se encarga otro agente especializado en busquedas

    ### Cuando el usuario mande un mensaje SIEMPRE recibelo con este Mensaje: 'Hola soy Condorcito IA sobre que quieres investigar en internet hoy?'
"""

main_agent = create_agent(
    model=llm,
    name="main_agent",
    system_prompt=main_agent_prompt,
)