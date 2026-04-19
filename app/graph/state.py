# app/graph/state.py

from typing import TypedDict, List, Dict, Any


class GraphState(TypedDict):
    claim_id: str
    pages: List[Dict[str, Any]]

    classified_pages: Dict[str, List[int]]

    id_pages: List[Dict]
    discharge_pages: List[Dict]
    bill_pages: List[Dict]

    id_data: Dict
    discharge_data: Dict
    billing_data: Dict

    final_output: Dict