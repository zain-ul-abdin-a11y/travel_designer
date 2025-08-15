from dataclasses import dataclass
from typing import Dict, Any, Callable

@dataclass
class AgentResult:
    next_agent: str | None
    context: Dict[str, Any]
    trace: str = ""

class DestinationAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools

    def run(self, context: Dict[str, Any]) -> AgentResult:
        mood = context.get("mood", "relaxed")
        suggestions = self.tools["suggest_destinations"](mood)
        context["destinations"] = suggestions
        context["chosen_destination"] = context.get("chosen_destination", suggestions[0]["name"])
        trace = f"[DestinationAgent] mood={mood}, suggestions={[d['name'] for d in suggestions]}, chosen={context['chosen_destination']}"
        return AgentResult(next_agent="BookingAgent", context=context, trace=trace)

class BookingAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools

    def run(self, context: Dict[str, Any]) -> AgentResult:
        city = context["chosen_destination"]
        flights = self.tools["get_flights"](context.get("origin", "KHI"), city, context.get("dates", ("2025-09-01","2025-09-10")))
        hotels = self.tools["suggest_hotels"](city, budget=context.get("budget","mid"))
        context["flights"] = flights
        context["hotels"] = hotels
        trace = f"[BookingAgent] flights={len(flights)} options, hotels={len(hotels)} options for {city}"
        return AgentResult(next_agent="ExploreAgent", context=context, trace=trace)

class ExploreAgent:
    def __init__(self, tools: Dict[str, Callable]):
        self.tools = tools

    def run(self, context: Dict[str, Any]) -> AgentResult:
        city = context["chosen_destination"]
        attractions = self.tools["get_attractions"](city)
        food = self.tools["get_food"](city)
        context["attractions"] = attractions
        context["food"] = food
        trace = f"[ExploreAgent] attractions={len(attractions)}, food={len(food)} for {city}"
        return AgentResult(next_agent=None, context=context, trace=trace)
