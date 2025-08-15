from travel_designer.tools import suggest_destinations, get_flights, suggest_hotels, get_attractions, get_food
from travel_designer.runner import Runner

def main():
    tools = {
        "suggest_destinations": suggest_destinations,
        "get_flights": get_flights,
        "suggest_hotels": suggest_hotels,
        "get_attractions": get_attractions,
        "get_food": get_food,
    }
    runner = Runner(tools)
    context = {
        "origin": "KHI",
        "mood": "culture",
        "budget": "mid",
        "dates": ("2025-09-01","2025-09-10"),
        "chosen_destination": "Barcelona",
    }
    result = runner.run("DestinationAgent", context)
    print("=== AI Travel Designer Agent ===")
    print("Destination:", result["chosen_destination"])
    print("Flights:", result["flights"])
    print("Hotels:", result["hotels"])
    print("Attractions:", result["attractions"])
    print("Food:", result["food"])
    print("\n-- Handoff Trace --")
    for step in result["_trace"]:
        print(step)

if __name__ == "__main__":
    main()
