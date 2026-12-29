# chatbot_only.py - InsureFind Chatbot - Full Fixed Version

SCHEMES = [
    {"id": "pmjay", "name": "Ayushman Bharat - PMJAY", "type": "Health", "premium": "Free", "coverage": "Rs 5 Lakh per family per year", "age": "0-100", "benefits": "Govt and empanelled private hospitalukalil free treatment, cashless treatment", "documents": "Aadhaar Card, Ration Card", "link": "https://pmjay.gov.in"},
    {"id": "pmjjby", "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana - PMJJBY", "type": "Life", "premium": "Rs 436 per year", "coverage": "Rs 2 Lakh", "age": "18-50", "benefits": "Maranam sambhavichal Rs 2 Lakh life cover", "documents": "Aadhaar Card, Bank Account", "link": "https://jansuraksha.gov.in"},
    {"id": "pmsby", "name": "Pradhan Mantri Suraksha Bima Yojana - PMSBY", "type": "Accident", "premium": "Rs 20 per year", "coverage": "Rs 2 Lakh", "age": "18-70", "benefits": "Accident maranam / disability undayal Rs 2 Lakh cover", "documents": "Aadhaar Card, Bank Account", "link": "https://jansuraksha.gov.in"},
    {"id": "pmfby", "name": "Pradhan Mantri Fasal Bima Yojana - PMFBY", "type": "Crop", "premium": "1.5% to 2% of sum insured", "coverage": "Full crop loss cover", "age": "18-100", "benefits": "Vellapokkam, vedi, keedanasam kondulla vilanasham cover cheyyum", "documents": "Aadhaar Card, Land Records, Bank Account", "link": "https://pmfby.gov.in"},
    {"id": "apy", "name": "Atal Pension Yojana - APY", "type": "Pension", "premium": "Rs 42 to Rs 1454 per month", "coverage": "Rs 1000 to Rs 5000 monthly pension", "age": "18-40", "benefits": "60 vayassinu shesham urappaya masam pension", "documents": "Aadhaar Card, Bank Account", "link": "https://npscra.nsdl.co.in"},
]

def find_scheme(text):
    text = text.lower()
    for s in SCHEMES:
        if s["id"] in text:
            return s
    if "ayushman" in text or "health" in text:
        return SCHEMES[0]
    if "jeevan" in text or "life" in text:
        return SCHEMES[1]
    if "suraksha" in text or "accident" in text:
        return SCHEMES[2]
    if "fasal" in text or "crop" in text or "krishi" in text:
        return SCHEMES[3]
    if "pension" in text or "atal" in text:
        return SCHEMES[4]
    return None

def get_reply(msg):
    msg = msg.lower()
    if any(w in msg for w in ["hi", "hello", "hey", "hai", "namaskaram"]):
        return "Namaskaram! Njan InsureFind Bot aanu. Eth scheme vendathu? Health, Life, Accident, Crop, Pension?"
    if any(w in msg for w in ["thank", "thanks", "nanni"]):
        return "Welcome! Vere ethelum scheme ariyano?"
    if any(w in msg for w in ["ok", "sheri", "ariyalo"]):
        return "Ok, vere enthelum chodikkamo? 'list' ennu type cheythal schemes kaanam."
    if "bye" in msg:
        return "Bye! Nanni."
    if any(w in msg for w in ["list", "ella", "schemes", "enthellam"]):
        reply = "Available Schemes:\n\n"
        for s in SCHEMES:
            reply += "- " + s["name"] + " - " + s["premium"] + " | Cover: " + s["coverage"] + "\n"
        return reply + "\nType scheme name for details. Eg: Ayushman"
    scheme = find_scheme(msg)
    if scheme:
        return scheme["name"] + "\n\nPremium: " + scheme["premium"] + "\nCover: " + scheme["coverage"] + "\nAge: " + scheme["age"] + "\nBenefits: " + scheme["benefits"] + "\nDocuments: " + scheme["documents"] + "\nApply: " + scheme["link"]
    return "Manasilayilla. 'Ayushman', 'PMJJBY', 'Crop' ennu type cheythu nokku. Alle 'List' ennu type cheyyu."

print("Chatbot started. Exit cheyyan exit type cheyyu.")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Bot: Bye")
        break
    print("Bot:", get_reply(user_input))
