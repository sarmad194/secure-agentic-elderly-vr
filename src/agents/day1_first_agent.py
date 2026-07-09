# day1_first_agent.py
# A minimal rule-based agent skeleton for elderly wellbeing monitoring.
# Day 1: the LLM "brain" is simulated with simple logic.
# Later days: we swap in a real LLM via LangChain.

class WellbeingAgent:
    def __init__(self):
        # MEMORY: what the agent knows so far
        self.memory = []

    # TOOLS: the agent's "hands"
    def tool_analyze_video(self, video_id):
        # Placeholder — Day 4 replaces this with real computer vision
        return {"video": video_id, "activity": "low", "mood": "neutral"}

    def tool_queue_vr(self, resident, content):
        return f"VR '{content}' queued for {resident}"

    # BRAIN + PLANNER: decide what to do based on observations
    def think(self, observation):
        if observation.get("activity") == "low":
            return ("queue_vr", "cognitive_stimulation_garden")
        return ("do_nothing", None)

    # THE ReAct LOOP
    def run(self, video_id, resident):
        obs = self.tool_analyze_video(video_id)        # ACT + OBSERVE
        self.memory.append(obs)                        # REMEMBER
        decision, content = self.think(obs)            # REASON
        if decision == "queue_vr":
            result = self.tool_queue_vr(resident, content)  # ACT
            self.memory.append(result)
            return result
        return "No action needed."

agent = WellbeingAgent()
print(agent.run("room12_clip.mp4", "Resident_12"))