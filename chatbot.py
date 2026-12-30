# chatbot.py - InsureFind Chatbot - Proper English Version

SCHEMES = [
    {"id": "pmjay", "name": "Ayushman Bharat - PMJAY", "type": "Health", "premium": "Free", "coverage": "Rs 5 Lakh per family per year", "age": "0-100", "benefits": "Free and cashless treatment in government and empanelled private hospitals", "documents": "Aadhaar Card, Ration Card", "link": "https://pmjay.gov.in"},
    {"id": "pmjjby", "name": "Pradhan Mantri Jeevan Jyoti Bima Yojana - PMJJBY", "type": "Life", "premium": "Rs 436 per year", "coverage": "Rs 2 Lakh", "age": "18-50", "benefits": "Rs 2 Lakh life cover in case of death", "documents": "Aadhaar Card, Bank Account", "link": "https://jansuraksha.gov.in"},
    {"id": "pmsby", "name": "Pradhan Mantri Suraksha Bima Yojana - PMSBY", "type": "Accident", "premium": "Rs 20 per year", "coverage": "Rs 2 Lakh", "age": "18-70", "benefits": "Rs 2 Lakh cover for accidental death or disability", "documents": "Aadhaar Card, Bank Account", "link": "https://jansuraksha.gov.in"},
    {"id": "pmfby", "name": "Pradhan Mantri Fasal Bima Yojana - PMFBY", "type": "Crop", "premium": "1.5% to 2% of sum insured", "coverage": "Full crop loss cover", "age": "18-100", "benefits": "Covers crop loss due to flood, drought, and pest attack", "documents": "Aadhaar Card, Land Records, Bank Account", "link": "https://pmfby.gov.in"},
    {"id": "apy", "name": "Atal Pension Yojana - APY", "type": "Pension", "premium": "Rs 42 to Rs 1454 per month", "coverage": "Rs 1000 to Rs 5000 monthly pension", "age": "18-40", "benefits": "Guaranteed monthly pension after the age of 60", "documents": "Aadhaar Card, Bank Account", "link": "https://npscra.nsdl.co.in"},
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
        return "Hello! I am the InsureFind Bot. Which scheme are you looking for? Health, Life, Accident, Crop, or Pension?"
    if any(w in msg for w in ["thank", "thanks"]):
        return "You are welcome! Would you like to know about any other scheme?"
    if any(w in msg for w in ["ok", "okay"]):
        return "Okay. Do you want to ask anything else? Type 'list' to see all schemes."
    if "bye" in msg:
        return "Goodbye! Thank you for using InsureFind."
    if any(w in msg for w in ["list", "all", "schemes"]):
        reply = "Available Schemes:\n\n"
        for s in SCHEMES:
            reply += "- " + s["name"] + " - " + s["premium"] + " | Cover: " + s["coverage"] + "\n"
        return reply + "\nType a scheme name for details. Example: Ayushman"
    scheme = find_scheme(msg)
    if scheme:
        return scheme["name"] + "\n\nPremium: " + scheme["premium"] + "\nCover: " + scheme["coverage"] + "\nAge: " + scheme["age"] + "\nBenefits: " + scheme["benefits"] + "\nDocuments: " + scheme["documents"] + "\nApply: " + scheme["link"]
    return "Sorry, I did not understand. Try typing 'Ayushman', 'PMJJBY', or 'Crop'. Or type 'List' to see all schemes."
