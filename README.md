# AI Travel Designer Agent

**Agents:** DestinationAgent → BookingAgent → ExploreAgent
**Tools:** suggest_destinations, get_flights, suggest_hotels, get_attractions, get_food

## How it Works
- The **Runner** starts with `DestinationAgent` and orchestrates **handoffs** between agents.
- Each agent returns a `next_agent` key and a `context` update.
- Tools are registered in `tools.py` and called by agents.

## Run
```bash
python travel_designer/main.py
```

- The script will print a **handoff trace** you can screenshot for submission.
