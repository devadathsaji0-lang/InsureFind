
# chatbot.py - InsureFind Smart Insurance Chatbot

from schemes_data import SCHEMES
import re

# Scheme aliases for easy recognition
SCHEME_KEYWORDS = {
    "pmjay": [
        "pmjay", "ayushman", "ayushman bharat",
        "health", "health insurance", "arogya",
        "medical insurance", "aarogya"
    ],
    "pmjjby": [
        "pmjjby", "jeevan jyoti", "life",
        "life insurance", "jeevan"
    ],
    "pmsby": [
        "pmsby", "suraksha bima", "accident",
        "accident insurance", "suraksha"
    ],
    "pmfby": [
        "pmfby", "fasal bima", "crop",
        "crop insurance", "farmer", "krishi"
    ],
    "apy": [
        "apy", "atal pension", "pension",
        "retirement"
    ]
}


def normalize(text):
    return re.sub(r"\s+", " ", text.lower().strip())


def is_malayalam(text):
    return any("\u0D00" <= char <= "\u0D7F" for char in text)


def find_scheme(message):

    msg = normalize(message)

    # First check scheme ID and aliases
    for scheme in SCHEMES:
        scheme_id = scheme["id"]

        if scheme_id in msg:
            return scheme

        keywords = SCHEME_KEYWORDS.get(scheme_id, [])

        for keyword in keywords:
            if keyword in msg:
                return scheme

    return None


def get_scheme_details(scheme, malayalam=False):

    name = scheme["name_en"]
    scheme_type = scheme["type"]
    premium = scheme["premium"]
    coverage = scheme["coverage"]
    benefits = scheme["benefits_ml"] if malayalam else scheme["benefits_en"]
    documents = scheme["documents"]
    link = scheme["link"]

    if malayalam:
        return (
            f"**{name}**\n\n"
            f"ഇൻഷുറൻസ് വിഭാഗം: {scheme_type}\n\n"
            f"പ്രീമിയം: {premium}\n\n"
            f"കവറേജ്: {coverage}\n\n"
            f"ആനുകൂല്യങ്ങൾ: {benefits}\n\n"
            f"ആവശ്യമായ രേഖകൾ: {documents}\n\n"
            f"കൂടുതൽ വിവരങ്ങൾക്കും അപേക്ഷയ്ക്കും:\n{link}\n\n"
            "കുറിപ്പ്: യോഗ്യതയും നിബന്ധനകളും ഔദ്യോഗിക വെബ്സൈറ്റിൽ പരിശോധിക്കുക."
        )

    return (
        f"**{name}**\n\n"
        f"Category: {scheme_type}\n\n"
        f"Premium: {premium}\n\n"
        f"Coverage: {coverage}\n\n"
        f"Benefits: {benefits}\n\n"
        f"Required Documents: {documents}\n\n"
        f"Official Website: {link}\n\n"
        "Note: Please verify eligibility and current scheme "
        "conditions through the official website."
    )


def get_scheme_list(malayalam=False):

    if malayalam:
        reply = "ലഭ്യമായ സർക്കാർ ഇൻഷുറൻസ് പദ്ധതികൾ:\n\n"
    else:
        reply = "Available Government Insurance Schemes:\n\n"

    for scheme in SCHEMES:
        reply += (
            f"• {scheme['name_en']}\n"
            f"  Category: {scheme['type']}\n"
            f"  Premium: {scheme['premium']}\n\n"
        )

    if malayalam:
        reply += "കൂടുതൽ വിവരങ്ങൾക്ക് ഒരു പദ്ധതിയുടെ പേര് ചോദിക്കുക."
    else:
        reply += "Ask me about any scheme to know more details."

    return reply


def get_reply(message):

    if not message or not message.strip():
        return "Please enter a question."

    msg = normalize(message)
    malayalam = is_malayalam(message)

    # Greeting
    greetings = [
        "hi", "hello", "hey", "hai",
        "namaskaram", "good morning",
        "good afternoon", "good evening"
    ]

    if any(word in msg for word in greetings):
        if malayalam:
            return (
                "നമസ്കാരം! Welcome to InsureFind. 😊\n\n"
                "നിങ്ങൾക്ക് ഏത് ഇൻഷുറൻസ് പദ്ധതിയെക്കുറിച്ചാണ് "
                "അറിയേണ്ടത്?\n\n"
                "Health, Life, Accident, Crop or Pension?"
            )

        return (
            "Hello! Welcome to InsureFind. 😊\n\n"
            "I can help you find government insurance schemes.\n\n"
            "Choose: Health, Life, Accident, Crop or Pension."
        )

    # Thank you
    if any(word in msg for word in ["thank", "thanks", "thankyou"]):
        return "You're welcome! 😊 Feel free to ask about another scheme."

    # Goodbye
    if any(word in msg for word in ["bye", "goodbye"]):
        return "Thank you for using InsureFind. Have a great day!"

    # List all schemes
    list_words = [
        "list", "all schemes", "show schemes",
        "available schemes", "scheme list",
        "all insurance", "എല്ലാ പദ്ധതികളും"
    ]

    if any(word in msg for word in list_words):
        return get_scheme_list(malayalam)

    # Find matching scheme
    scheme = find_scheme(msg)

    if scheme:
        return get_scheme_details(scheme, malayalam)

    # General help
    help_words = ["help", "what can you do", "options", "menu"]

    if any(word in msg for word in help_words):
        return (
            "I can provide information about:\n\n"
            "1. Ayushman Bharat (PMJAY)\n"
            "2. PMJJBY - Life Insurance\n"
            "3. PMSBY - Accident Insurance\n"
            "4. PMFBY - Crop Insurance\n"
            "5. APY - Pension Scheme\n\n"
            "Type a scheme name or category to continue."
        )

    # Unknown question
    if malayalam:
        return (
            "ക്ഷമിക്കണം, നിങ്ങളുടെ ചോദ്യം മനസ്സിലായില്ല. 😊\n\n"
            "ദയവായി Health, Life, Accident, Crop, Pension "
            "അല്ലെങ്കിൽ പദ്ധതിയുടെ പേര് ചോദിക്കുക."
        )

    return (
        "Sorry, I couldn't understand your question. 😊\n\n"
        "Try asking about:\n"
        "• Health Insurance\n"
        "• Life Insurance\n"
        "• Accident Insurance\n"
        "• Crop Insurance\n"
        "• Pension Schemes\n\n"
        "Type 'List' to see all available schemes."
    )
