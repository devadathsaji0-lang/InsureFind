# chatbot.py - No hardcoded data, reads from SQLite + Step-by-step flow
import re, difflib
from database import get_all_schemes, get_scheme_by_category, save_session, get_session

# session_id -> step state, in-memory (for demo). Team can move to DB later.
FLOW = {}

TEXT = {
 "en": {
  "welcome": "Hello! I am InsureFind Assistant.\n\nWhich insurance scheme are you looking for?\nHealth, Life, Accident, Crop or Pension?",
  "ask_age": "You selected {cat}. To check eligibility, what is your age? (Example: 25)",
  "ask_job": "Thanks. What is your occupation / annual income? (Example: Farmer, Student, Worker, Below 2 Lakh)",
  "eligible": "You are ELIGIBLE for {name} because your age ({age}) falls within the {min}-{max} limit.\n\nCategory: {cat}\nPremium: {premium}\nCover: {coverage}\nBenefits: {benefits}\nDocuments: {docs}\n\nOfficial Website: {link}\n\nNote: Please verify eligibility and current scheme conditions through the official website.",
  "not_eligible": "Sorry, you may NOT be eligible for {name} because your age ({age}) is outside the {min}-{max} limit.\n\nTry another category: Health, Life, Accident, Crop, Pension",
  "unknown": "Sorry, I did not understand. Did you mean Health, Life, Accident, Crop or Pension?\n\nTry: 'Health' or 'I am 25, farmer'",
  "thanks": "You are welcome! Feel free to ask about another scheme.",
  "list_title": "All Schemes:\n\n",
 },
 "ml": {
  "welcome": "Hello! Njan InsureFind Assistant aanu.\n\nEthu insurance scheme aanu vendathu?\nHealth, Life, Accident, Crop, Pension?",
  "ask_age": "Nee {cat} select cheythu. Eligibility check cheyyan, ninte vayassu entha? (Example: 25)",
  "ask_job": "Thanks. Ninte joli / varshika varumanam entha? (Example: Farmer, Student, Worker, 2 Lakh in thazhe)",
  "eligible": "Nee {name} nu ELIGIBLE aanu, kaaranam ninte vayassu ({age}) {min}-{max} limit il aanu.\n\nCategory: {cat}\nPremium: {premium}\nCover: {coverage}\nBenefits: {benefits}\nDocuments: {docs}\n\nOfficial Website: {link}\n\nNote: Eligibility official website il verify cheyyu.",
  "not_eligible": "Sorry, nee {name} nu eligible alla, kaaranam ninte vayassu ({age}) {min}-{max} limit il alla.\n\nVeroru category try cheyyu: Health, Life, Accident, Crop, Pension",
  "unknown": "Sorry, enikku manassilayilla. Health, Life, Accident, Crop, Pension ennaal undo?\n\nTry: 'Health' or 'I am 25, farmer'",
  "thanks": "You are welcome! Veroru scheme kurichu chodikkam.",
  "list_title": "Ella Schemes:\n\n",
 }
}

def fuzzy_category(msg):
    words = ["health","life","accident","crop","pension","all"]
    # handles "helth insurnce", "accidnt" etc
    tokens = re.findall(r"[a-z]+", msg.lower())
    for t in tokens:
        m = difflib.get_close_matches(t, words, n=1, cutoff=0.6)
        if m: return m[0]
    return None

def get_reply(msg, lang="en", session_id="default"):
    t = TEXT.get(lang, TEXT["en"])
    m = msg.lower().strip()
    state = FLOW.get(session_id, {})
    schemes = get_all_schemes()

    if any(w in m for w in ["hi","hello","hey","hai","namaskaram"]):
        FLOW[session_id] = {}
        return t["welcome"]
    if any(w in m for w in ["thank","thanks","nanni"]):
        return t["thanks"]
    if "list" in m or "all schemes" in m:
        r = t["list_title"]
        for s in schemes:
            r += f"- {s['name']}\nCategory: {s['category']}\nPremium: {s['premium']}\n\n"
        r += "Ask me about a scheme to know more details."
        return r

    # STEP 2: User already gave age, now asking job
    if state.get("step") == "ask_job":
        age = state.get("age")
        save_session(session_id, age=age, occupation=msg, last_scheme=state.get("cat"))
        cat = state.get("cat")
        s = get_scheme_by_category(cat)
        FLOW[session_id] = {}
        if not s: return t["unknown"]
        if s["min_age"] <= age <= s["max_age"]:
            return t["eligible"].format(name=s["name"], age=age, min=s["min_age"], max=s["max_age"], cat=s["category"], premium=s["premium"], coverage=s["coverage"], benefits=s["benefits_ml"] if lang=="ml" else s["benefits_en"], docs=s["documents"], link=s["link"])
        return t["not_eligible"].format(name=s["name"], age=age, min=s["min_age"], max=s["max_age"])

    # STEP 1: User already selected category, now giving age
    if state.get("step") == "ask_age":
        num = re.search(r"(\d{1,3})", m)
        if num:
            FLOW[session_id] = {"step":"ask_job","age":int(num.group(1)),"cat":state["cat"]}
            return t["ask_job"]
        return t["ask_age"].format(cat=state["cat"])

    # Direct: "I am 25 farmer" -> save and give result
    age_match = re.search(r"(\d{1,3})", m)
    if age_match and any(w in m for w in ["i am","age","farmer","student","worker"]):
        age = int(age_match.group(1))
        cat = fuzzy_category(m) or "accident"
        save_session(session_id, age=age, occupation=msg, last_scheme=cat)
        s = get_scheme_by_category(cat)
        if s and s["min_age"] <= age <= s["max_age"]:
            return t["eligible"].format(name=s["name"], age=age, min=s["min_age"], max=s["max_age"], cat=s["category"], premium=s["premium"], coverage=s["coverage"], benefits=s["benefits_ml"] if lang=="ml" else s["benefits_en"], docs=s["documents"], link=s["link"])
        elif s:
            return t["not_eligible"].format(name=s["name"], age=age, min=s["min_age"], max=s["max_age"])

    # NEW: User selects category -> start flow
    cat = fuzzy_category(m)
    if cat and cat != "all":
        FLOW[session_id] = {"step":"ask_age","cat":cat}
        return t["ask_age"].format(cat=cat.capitalize())

    return t["unknown"]
