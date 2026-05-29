from Graph.Nodes import main_node, investigador_node, analista_node, redactor_node
from Graph.State import State
from langgraph.graph import StateGraph, START, END 
from langchain.messages import HumanMessage

from dotenv import load_dotenv
load_dotenv(override=True)


def main():
    graph = StateGraph(State)                     # Iniciar grafo

    graph.add_node("main", main_node)             # Extrae topic
    graph.add_node("research", investigador_node) # Investigar
    graph.add_node("analysis", analista_node)     # Analizar
    graph.add_node("redactor", redactor_node)     # Redactar

    graph.add_edge(START, "main")

    graph.add_edge("main", "research")
    graph.add_edge("research", "analysis")
    graph.add_edge("analysis", "redactor")

    graph.add_edge("redactor", END)

    app = graph.compile()

    messages = [HumanMessage(content="Investiga el mercado de vehículos eléctricos en México, analiza los precios, genera una gráfica de barras y entrégame un reporte en PDF")]
    messages = app.invoke({"messages": messages})

    for m in messages["messages"]:
        m.pretty_print()


if __name__ == "__main__":
    main()
