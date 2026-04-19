# app/agents/aggregator.py

def aggregator_node(state):
    state["final_output"] = {
        "claim_id": state["claim_id"],
        "id_data": state.get("id_data", {}),
        "discharge_data": state.get("discharge_data", {}),
        "billing_data": state.get("billing_data", {}),
    }
    return state