def suggest_destinations(mood: str):
    db = {
        "relaxed": [{"name":"Kyoto"},{"name":"Bali"},{"name":"Santorini"}],
        "adventure": [{"name":"Cappadocia"},{"name":"Queenstown"},{"name":"Banff"}],
        "culture": [{"name":"Barcelona"},{"name":"Istanbul"},{"name":"Fez"}],
    }
    return db.get(mood, db["relaxed"])

def get_flights(origin: str, destination: str, dates: tuple[str,str]):
    depart, ret = dates
    return [
        {"airline":"PK","from":origin,"to":destination,"depart":depart,"price":450},
        {"airline":"QR","from":origin,"to":destination,"depart":depart,"price":600},
    ]

def suggest_hotels(city: str, budget: str="mid"):
    listings = [
        {"name": f"{city} Central Inn", "stars": 3, "price": 70},
        {"name": f"{city} Grand Hotel", "stars": 4, "price": 120},
        {"name": f"{city} Palace Resort", "stars": 5, "price": 220},
    ]
    if budget == "low":
        return listings[:1]
    if budget == "high":
        return listings[1:]
    return listings

def get_attractions(city: str):
    return [f"{city} Old Town", f"{city} Museum of Art", f"{city} Scenic Walk"]

def get_food(city: str):
    return [f"{city} Street Food Tour", f"{city} Signature Dish", f"{city} Night Market Bites"]
