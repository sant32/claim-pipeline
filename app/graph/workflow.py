# app/graph/workflow.py

from langgraph.graph import StateGraph, START, END
from app.graph.state import GraphState

from app.agents.segregator import segregator_node
from app.agents.id_agent import id_agent
from app.agents.discharge_agent import discharge_agent
from app.agents.billing_agent import bill_agent
from app.agents.aggregator import aggregator_node


def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("segregator", segregator_node)
    builder.add_node("id_agent", id_agent)
    builder.add_node("discharge_agent", discharge_agent)
    builder.add_node("bill_agent", bill_agent)
    builder.add_node("aggregator", aggregator_node)

    builder.add_edge(START, "segregator")

    builder.add_edge("segregator", "id_agent")
    builder.add_edge("segregator", "discharge_agent")
    builder.add_edge("segregator", "bill_agent")

    builder.add_edge("id_agent", "aggregator")
    builder.add_edge("discharge_agent", "aggregator")
    builder.add_edge("bill_agent", "aggregator")

    builder.add_edge("aggregator", END)

    return builder.compile()