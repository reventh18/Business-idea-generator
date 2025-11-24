import json

def load_ideas():
    with open("ideas.json", "r") as f:
        return json.load(f)

def find_business_idea(industry, audience, budget):
    ideas = load_ideas()

    for item in ideas:
        if (item["industry"].lower() == industry.lower() and
            item["audience"].lower() == audience.lower() and
            item["budget"].lower() == budget.lower()):
            return item["idea"]

    return "No matching business idea found. Try different options!"
