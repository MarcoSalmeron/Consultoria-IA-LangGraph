from Graph.State import State
from agents import agente_investigador, agente_analista, agente_redactor
from langchain.messages import HumanMessage

def investigador_node(state: State) -> State:
    # Tomar el último mensaje humano como topic
    topic = state["messages"][-1].content

    # Invocar al agente con ese topic
    response = agente_investigador.invoke(
        {"messages": [HumanMessage(content=topic)]},
        config={"recursion_limit": 15}
        )

    print(f'Tipo de Dato en respuesta del nodo investigador{type(response), response}')
    # Si el agente devuelve un objeto tipado (ReporteInvestigacion)
    if hasattr(response, "model_dump_json"):
        # Es una instancia de Pydantic → conviértelo a JSON string
        research_str = response.model_dump_json()
    elif isinstance(response, dict) and "structured_response" in response:
        # Caso en que venga envuelto en dict
        research_str = response["structured_response"].model_dump_json()
    else:
        # Fallback: tomar el contenido del último mensaje
        research_str = str(response["messages"][-1].content)

    return {**state, "research": research_str}


def analista_node(state: State) -> State:  
    response = agente_analista.invoke({"messages": [HumanMessage(content=state["research"])]})  
    last_msg = response["messages"][-1]  # AIMessage con el nombre del archivo  
    return {**state, "messages": state["messages"] + [last_msg]}  
  
def redactor_node(state: State) -> State:  
    response = agente_redactor.invoke({  
        "messages": [  
            HumanMessage(content=f"Resumen: {state['research']}, Gráfica: {state['messages'][-1].content}")  
        ]  
    })  
    last_msg = response["messages"][-1]  
    return {**state, "messages": state["messages"] + [last_msg]}