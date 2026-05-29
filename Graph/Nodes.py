from Graph.State import State
from agents import main_agent, agente_investigador, agente_analista, agente_redactor
from langchain.messages import HumanMessage

def main_node(state: State) -> State:
    # El main_agent solo da la bienvenida
    response = main_agent.invoke({"messages": state["messages"]})
    last_msg = response["messages"][-1]
    # Guardamos el topic en el estado
    return {**state, "topic": str(last_msg)}

def investigador_node(state: State) -> State:
    # Usa el topic para hacer la investigación
    response = agente_investigador.invoke({"messages": [HumanMessage(content=state["topic"])]})
    return {**state, "research": response}

def analista_node(state: State) -> State:
    # Usa el research para generar la gráfica
    response = agente_analista.invoke({"messages": [HumanMessage(content=state["research"])]})
    return {**state, "messages": state["messages"] + [response]}

def redactor_node(state: State) -> State:
    # Usa research + gráfica para generar el PDF final
    response = agente_redactor.invoke({
        "messages": [
            HumanMessage(content=f"Resumen: {state['research']}, Gráfica: {state['messages'][-1].content}")
        ]
    })
    return {**state, "messages": state["messages"] + [response]}