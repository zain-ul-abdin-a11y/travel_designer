from typing import Dict, Any
from travel_designer.agents import DestinationAgent, BookingAgent, ExploreAgent

class Runner:
    def __init__(self, tools):
        self.tools = tools
        self.agent_map = {
            "DestinationAgent": DestinationAgent(self.tools),
            "BookingAgent": BookingAgent(self.tools),
            "ExploreAgent": ExploreAgent(self.tools),
        }

    def run(self, start_agent: str, context: Dict[str, Any]) -> Dict[str, Any]:
        trace = []
        current = start_agent
        while current:
            agent = self.agent_map[current]
            result = agent.run(context)
            context = result.context
            trace.append(result.trace)
            current = result.next_agent
        context["_trace"] = trace
        return context
