# day2_video_ingestion_agent.py
# Day 2: Video ingestion trigger agent rebuilt as a LangGraph state machine.
# Teaching version: the "brain" node uses rules; the comments show exactly
# where a real LLM plugs in (Day 3+ adds security, Day 4 adds real CV).

from typing import TypedDict
from langgraph.graph import StateGraph, END

# ---------- 1. THE STATE ----------
# The shared "patient chart" that travels through every node.
class PipelineState(TypedDict):
    video_id: str        # which clip arrived
    resident: str        # whose room it came from
    metadata: dict       # filled in by the analysis node
    decision: str        # filled in by the reasoning node
    result: str          # filled in by the action node

# ---------- 2. THE NODES (each is just a function: state in, updates out) ----------

def ingest_node(state: PipelineState) -> dict:
    """Receives a new video file event. Later: watches a real folder/camera feed."""
    print(f"[INGEST] New video received: {state['video_id']}")
    return {}  # nothing to add yet; ingestion just confirms arrival

def analyze_node(state: PipelineState) -> dict:
    """Simulated computer vision. Day 4 replaces this with a real PyTorch model."""
    fake_cv_output = {"activity": "low", "mood": "neutral", "persons_detected": 1}
    print(f"[ANALYZE] Metadata extracted: {fake_cv_output}")
    return {"metadata": fake_cv_output}

def decide_node(state: PipelineState) -> dict:
    """The BRAIN. Today: rules. Tomorrow: an LLM call, e.g.
       llm.invoke(f'Given metadata {state[\"metadata\"]}, choose an action...')"""
    md = state["metadata"]
    if md["persons_detected"] == 0:
        decision = "alert_staff"          # empty room when it shouldn't be
    elif md["activity"] == "low":
        decision = "queue_vr"             # cognitive stimulation opportunity
    else:
        decision = "log_only"
    print(f"[DECIDE] Decision: {decision}")
    return {"decision": decision}

def act_vr_node(state: PipelineState) -> dict:
    result = f"VR 'memory_garden' queued for {state['resident']}"
    print(f"[ACT] {result}")
    return {"result": result}

def act_alert_node(state: PipelineState) -> dict:
    result = f"ALERT sent to staff: check on {state['resident']}"
    print(f"[ACT] {result}")
    return {"result": result}

def act_log_node(state: PipelineState) -> dict:
    result = "Normal activity, event logged."
    print(f"[ACT] {result}")
    return {"result": result}

# ---------- 3. THE ROUTER (conditional edge: which path after deciding?) ----------
def route_decision(state: PipelineState) -> str:
    return state["decision"]   # returns "queue_vr", "alert_staff", or "log_only"

# ---------- 4. WIRE THE GRAPH ----------
graph = StateGraph(PipelineState)
graph.add_node("ingest", ingest_node)
graph.add_node("analyze", analyze_node)
graph.add_node("decide", decide_node)
graph.add_node("queue_vr", act_vr_node)
graph.add_node("alert_staff", act_alert_node)
graph.add_node("log_only", act_log_node)

graph.set_entry_point("ingest")
graph.add_edge("ingest", "analyze")
graph.add_edge("analyze", "decide")
graph.add_conditional_edges("decide", route_decision, {
    "queue_vr": "queue_vr",
    "alert_staff": "alert_staff",
    "log_only": "log_only",
})
graph.add_edge("queue_vr", END)
graph.add_edge("alert_staff", END)
graph.add_edge("log_only", END)

app = graph.compile()

# ---------- 5. RUN ----------
if __name__ == "__main__":
    final_state = app.invoke({
        "video_id": "room12_clip_0847.mp4",
        "resident": "Resident_12",
        "metadata": {}, "decision": "", "result": ""
    })
    print(f"\n[DONE] Final result: {final_state['result']}")