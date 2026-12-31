# chatbot.py
# InsureFind - Chatbot
# Data: schemes_data.py il ninnu edukkum - database.py venda

import re
import difflib
from schemes_data import SCHEMES

# User nte flow track cheyyan - Age chodichu, Job chodichu...
FLOW = {}

TEXT = {
    "en": {
        "welcome": "Hello! I am InsureFind Assistant.\n\nWhich insurance scheme are you looking for?\nHealth, Life, Accident, Crop or Pension?",
        "ask_age": "You selected {cat}. To check eligibility, what is your age? (Example: 25)",
        "ask_job": "Thanks. What is your occupation / annual income? (Example: Farmer, Student, Worker, Below 2 Lakh)",
        "eligible": "You are ELIGIBLE for {name} because your age ({age}) falls within the {min}-{max} limit.\n\nCategory: {cat}\nPremium: {premium}\nCover: {coverage}\nBenefits: {benefits}\nDocuments: {docs}\n\nOfficial Website: {link}\n\nNote: Please verify eligibility and current scheme conditions through the official website.",
        "not_eligible": "Sorry, you may NOT be eligible for {name} because your age ({age}) is outside the {min}-{max} limit.\n\nTry another category: Health, Life, Accident, Crop, Pension",
        "unknown": "Sorry, I did not understand. Did you mean Health, Life, Accident, Crop or Pension?\n\nTry: Health or I am 25, farmer",
        "thanks": "You are welcome! Feel free to ask about another scheme.",
        "list_title": "All Schemes:\n\n",
    },
    "ml": {
        "welcome": "Hello! Njan InsureFind Assistant aanu.\n\nEthu insurance scheme aanu vendathu?\nHealth, Life, Accident, Crop, Pension?",
        "ask_age": "Nee {cat} select cheythu. Eligibility check cheyyan, ninte vayassu entha? (Example: 25)",
        "ask_job": "Thanks. Ninte joli / varshika varumanam entha? (Example: Farmer, Student, Worker, 2 Lakh in thazhe)",
        "eligible": "Nee {name} nu ELIGIBLE aanu, kaaranam ninte vayassu ({age}) {min}-{max} limit il aanu.\n\nCategory: {cat}\nPremium: {premium}\nCover: {coverage}\nBenefits: {benefits}\nDocuments: {docs}\n\nOfficial Website: {link}\n\nNote: Eligibility official website il verify cheyyu.",
        "not_eligible": "Sorry, nee {name} nu eligible alla, kaaranam ninte vayassu ({age}) {min}-{max} limit il alla.\n\nVeroru category try cheyyu: Health, Life, Accident, Crop, Pension",
        "unknown": "Sorry, enikku manassilayilla. Health, Life, Accident, Crop, Pension ennaal undo?\n\nTry: Health or I am 25, farmer",
        "thanks": "You are welcome! Veroru scheme kurichu chodikkam.",
        "list_title": "Ella Schemes:\n\n",
    }
}

def fuzzy_category(msg):
    # helth, accidnt pole spelling mistake undayalum manassilakum
    words = ["health", "life", "accident", "crop", "pension", "girl"]
    tokens = re.findall(r"[a-z]+", msg.lower())
    for t in tokens:
        m = difflib.get_close_matches(t, words, n=1, cutoff=0.6)
        if m:
            return m[0]
    return None

def find_by_cat(cat):
    if cat == "girl":
        for s in SCHEMES:
            if s["id"] == "ssy":
                return s
    for s in SCHEMES:
        if s["category"].lower() == cat.lower():
            return s
        if s["id"] == cat.lower():
            return s
    return None

def make_result(s, age, lang, t):
    benefits = s["benefits_ml"] if lang == "ml" else s["benefits_en"]
    if s["min_age"] <= age <= s["max_age"]:
        return t["eligible"].format(
            name=s["name"], age=age, min=s["min_age"], max=s["max_age"],
            cat=s["category"], premium=s["premium"], coverage=s["coverage"],
            benefits=benefits, docs=s["documents"], link=s["link"]
        )
    return t["not_eligible"].format(
        name=s["name"], age=age, min=s["min_age"], max=s["max_age"]
    )

def get_reply(msg, lang="en", session_id="default"):
    t = TEXT.get(lang, TEXT["en"])
    m = msg.lower().strip()
    state = FLOW.get(session_id, {})

    # 1. Hi / Hello
    if any(w in m for w in ["hi", "hello", "hey", "hai", "namaskaram"]):
        FLOW[session_id] = {}
        return t["welcome"]

    # 2. Thanks
    if any(w in m for w in ["thank", "thanks", "nanni"]):
        return t["thanks"]

    # 3. List - Ella schemes
    if "list" in m or "all schemes" in m or "ella" in m:
        r = t["list_title"]
        for s in SCHEMES:
            r += f"- {s['name']}\nCategory: {s['category']}\nPremium: {s['premium']}\n\n"
        r += "Ask me about a scheme to know more details."
        return r

    # 4. Compare
    if "compare" in m:
        return "PMJJBY vs PMSBY\n\nPMJJBY (Life): Rs 436/year - Rs 2 Lakh on death\nPMSBY (Accident): Rs 20/year - Rs 2 Lakh on accident\n\nBest: Take BOTH - Total Rs 456/year only."

    # 5. Step 2 - Job koduthu, ippo result kodukku
    if state.get("step") == "ask_job":
        age = state.get("age")
        cat = state.get("cat")
        s = find_by_cat(cat)
        FLOW[session_id] = {}
        if not s:
            return t["unknown"]
        return make_result(s, age, lang, t)

    # 6. Step 1 - Age koduthu, ippo job chodikkum
    if state.get("step") == "ask_age":
        num = re.search(r"(\d{1,3})", m)
        if num:
            FLOW[session_id] = {"step": "ask_job", "age": int(num.group(1)), "cat": state["cat"]}
            return t["ask_job"]
        return t["ask_age"].format(cat=state["cat"])

    # 7. Direct - I am 25, farmer
    age_match = re.search(r"(\d{1,3})", m)
    if age_match and any(w in m for w in ["i am", "age", "farmer", "student", "worker", "vayass"]):
        age = int(age_match.group(1))
        cat = fuzzy_category(m) or "accident"
        s = find_by_cat(cat)
        if s:
            return make_result(s, age, lang, t)

    # 8. Category select cheythu - Age chodikkum
    cat = fuzzy_category(m)
    if cat:
        FLOW[session_id] = {"step": "ask_age", "cat": cat}
        return t["ask_age"].format(cat=cat.capitalize())

    # 9. Manassilayilla
    return t["unknown"]
