# chatbot.py - InsureFind Chatbot
from schemes_data import SCHEMES

def detect_lang(text):
    for ch in text:
        if '\u0d00' <= ch <= '\u0d7f':
            return "ml"
    ml_words = ["entha", "evide", "ethra", "undo", "enikku", "vendam"]
    if any(w in text.lower() for w in ml_words):
        return "ml"
    return "en"

def find_scheme(text):
    text = text.lower()
    for s in SCHEMES:
        if s["id"].lower() in text:
            return s
        if "jeevan" in text and s["id"] == "pmjjby":
            return s
        if "suraksha" in text and s["id"] == "pmsby":
            return s
        if "ayushman" in text and s["id"] == "pmjay":
            return s
        if "fasal" in text and s["id"] == "pmfby":
            return s
        if "pension" in text and s["id"] == "apy":
            return s
    return None

def recommend_schemes(age, income, need):
    results = []
    for s in SCHEMES:
        reasons = []
        score = 0
        if s["age_min"] <= age <= s["age_max"]:
            score += 1
            reasons.append(f"Age {age} is within {s['age_min']}-{s['age_max']}")
        else:
            continue
        if s["income"] == "low" and income == "low":
            score += 1
            reasons.append("Low income - eligible for free scheme")
        if need == "health" and s["type"] == "Health Insurance":
            score += 2
            reasons.append("You asked for Health Insurance")
        if need == "crop" and s["type"] == "Crop Insurance":
            score += 2
            reasons.append("Farmer - crop insurance matched")
        if need == "life" and s["type"] == "Life Insurance":
            score += 2
        if need == "accident" and s["type"] == "Accident Insurance":
            score += 2
        if need == "pension" and s["type"] == "Pension":
            score += 2
        if score > 0:
            results.append({"scheme": s, "score": score, "reasons": reasons})
    return sorted(results, key=lambda x: x["score"], reverse=True)

def get_chatbot_reply(user_msg):
    lang = detect_lang(user_msg)
    msg = user_msg.lower()
    if any(w in msg for w in ["hi", "hello", "hey", "hai", "namaskaram"]):
        if lang == "ml":
            return "Namaskaram! Njan InsureFind Bot aanu. Eth scheme vendathu? Health, Life, Accident, Crop, Pension?"
        return "Hello! I am InsureFind Bot. Which scheme do you need? Health, Life, Accident, Crop or Pension?"
    if any(w in msg for w in ["list", "ella", "schemes", "enthellam"]):
        reply = "Available Schemes:\n\n" if lang == "en" else "Ulla Schemes:\n\n"
        for s in SCHEMES:
            reply += f"- {s['name_en']} - {s['premium']} | Cover: {s['coverage']}\n"
        return reply + "\nType scheme name for details. Eg: Ayushman"
    scheme = find_scheme(msg)
    if scheme:
        if lang == "ml":
            return f"{scheme['name_ml']}\n\nPremium: {scheme['premium']}\nCover: {scheme['coverage']}\nAge: {scheme['age_min']}-{scheme['age_max']}\nBenefits: {scheme['benefits_ml']}\nDocuments: {scheme['documents']}\nApply: {scheme['link']}"
        return f"{scheme['name_en']}\n\nPremium: {scheme['premium']}\nCover: {scheme['coverage']}\nAge: {scheme['age_min']}-{scheme['age_max']}\nBenefits: {scheme['benefits_en']}\nDocuments: {scheme['documents']}\nApply: {scheme['link']}"
    if lang == "ml":
        return "Manasilayilla. 'Ayushman', 'PMJJBY', 'Crop' ennu type cheythu nokku. Alle 'List' ennu type cheyyu."
    return "I didn't understand. Try 'Ayushman', 'PMJJBY', 'Crop' or type 'List'."
