import json
food_ratings = {"Organic dog food": 2 , "human food" : 10}
json.dumps(food_ratings)
print(food_ratings)

person = {
    "name": "Priya",
    "isTall": True,
    "hobbies": ["eating", "sleeping", "traveling"],
    "age": 8,
    "address": {
        "work": None,
        "home": ["India", "Delhi"]
    },
    "friends": [
        {
            "name": "Neha",
            "hobbies": ["eating", "sleeping", "reading"]
        },
        {
            "name": "Sneha",
            "hobbies": ["running", "swimming"]
        }
    ]
}