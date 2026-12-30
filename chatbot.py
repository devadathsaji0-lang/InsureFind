
# chatbot.py - InsureFind Smart Insurance Chatbot

from schemes_data import SCHEMES
import re

# Scheme aliases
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

    for scheme in SCHEMES:

        scheme_id = scheme["id"]

        if scheme_id in msg:
            return scheme

        for keyword in SCHEME_KEYWORDS.get(scheme_id, []):

            if keyword in msg:
                return scheme

    return None


# Find multiple schemes for comparison
def find_schemes(message):

    msg = normalize(message)
    found = []

    for scheme in SCHEMES:

        scheme_id = scheme["id"]
        keywords = SCHEME_KEYWORDS.get(scheme_id, [])

        matched = scheme_id in msg

        if not matched:
            matched = any(
                keyword in msg for keyword in keywords
            )

        if matched:
            found.append(scheme)

    return found


# Scheme information
def get_scheme_details(scheme, malayalam=False):

    name = scheme["name_en"]
    scheme_type = scheme["type"]
    premium = scheme["premium"]
    coverage = scheme["coverage"]
    benefits = (
        scheme["benefits_ml"]
        if malayalam else scheme["benefits_en"]
    )
    documents = scheme["documents"]
    link = scheme["link"]

    if malayalam:
        return (
            f"{name}\n\n"
            f"ഇൻഷുറൻസ് വിഭാഗം: {scheme_type}\n\n"
            f"പ്രീമിയം: {premium}\n\n"
            f"കവറേജ്: {coverage}\n\n"
            f"ആനുകൂല്യങ്ങൾ: {benefits}\n\n"
            f"ആവശ്യമായ രേഖകൾ: {documents}\n\n"
            f"ഔദ്യോഗിക വെബ്സൈറ്റ്: {link}\n\n"
            "യോഗ്യതയും നിലവിലെ നിബന്ധനകളും പരിശോധിക്കുക."
        )

    return (
        f"{name}\n\n"
        f"Category: {scheme_type}\n\n"
        f"Premium: {premium}\n\n"
        f"Coverage: {coverage}\n\n"
        f"Benefits: {benefits}\n\n"
        f"Required Documents: {documents}\n\n"
        f"Official Website: {link}\n\n"
        "Please verify current eligibility and scheme conditions "
        "through the official website."
    )


# List all schemes
def get_scheme_list(malayalam=False):

    reply = (
        "ലഭ്യമായ സർക്കാർ ഇൻഷുറൻസ് പദ്ധതികൾ:\n\n"
        if malayalam else
        "Available Government Insurance Schemes:\n\n"
    )

    for scheme in SCHEMES:

        reply += (
            f"• {scheme['name_en']}\n"
            f"Category: {scheme['type']}\n"
            f"Premium: {scheme['premium']}\n\n"
        )

    return reply


# Compare two schemes
def compare_schemes(schemes, malayalam=False):

    if len(schemes) < 2:
        return (
            "Please mention two scheme names.\n\n"
            "Example: Compare PMJJBY and PMSBY."
        )

    first = schemes[0]
    second = schemes[1]

    if malayalam:

        return (
            "📊 ഇൻഷുറൻസ് പദ്ധതി താരതമ്യം\n\n"

            f"ഒന്നാമത്തെ പദ്ധതി: {first['name_en']}\n"
            f"വിഭാഗം: {first['type']}\n"
            f"പ്രീമിയം: {first['premium']}\n"
            f"കവറേജ്: {first['coverage']}\n\n"

            f"രണ്ടാമത്തെ പദ്ധതി: {second['name_en']}\n"
            f"വിഭാഗം: {second['type']}\n"
            f"പ്രീമിയം: {second['premium']}\n"
            f"കവറേജ്: {second['coverage']}\n\n"

            "കുറിപ്പ്: രണ്ട് പദ്ധതികളും വ്യത്യസ്ത ആവശ്യങ്ങൾക്കുള്ളതാണ്. "
            "നിലവിലെ ഔദ്യോഗിക നിബന്ധനകൾ പരിശോധിക്കുക."
        )

    return (
        "📊 INSURANCE SCHEME COMPARISON\n\n"

        f"SCHEME 1: {first['name_en']}\n"
        f"Category: {first['type']}\n"
        f"Premium: {first['premium']}\n"
        f"Coverage: {first['coverage']}\n\n"

        f"SCHEME 2: {second['name_en']}\n"
        f"Category: {second['type']}\n"
        f"Premium: {second['premium']}\n"
        f"Coverage: {second['coverage']}\n\n"

        "Note: These schemes serve different purposes. "
        "Compare their official terms and eligibility before applying."
    )


# Main chatbot function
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

    if msg in greetings:

        if malayalam:
            return (
                "നമസ്കാരം! InsureFind-ലേക്ക് സ്വാഗതം. 😊\n\n"
                "Health, Life, Accident, Crop അല്ലെങ്കിൽ Pension "
                "പദ്ധതികളെക്കുറിച്ച് ചോദിക്കാം."
            )

        return (
            "Hello! Welcome to InsureFind. 😊\n\n"
            "I can help you find government insurance schemes."
        )

    # Thanks
    if msg in ["thank", "thanks", "thankyou", "thank you"]:
        return "You're welcome! 😊"

    # Goodbye
    if msg in ["bye", "goodbye"]:
        return "Thank you for using InsureFind!"

    # Comparison
    comparison_words = [
        "compare", "comparison", "difference between",
        "compare schemes", "താരതമ്യം"
    ]

    if any(word in msg for word in comparison_words):

        schemes = find_schemes(msg)

        return compare_schemes(schemes, malayalam)

    # List schemes
    list_words = [
        "list", "all schemes", "show schemes",
        "available schemes", "scheme list",
        "all insurance", "എല്ലാ പദ്ധതികളും"
    ]

    if any(word in msg for word in list_words):
        return get_scheme_list(malayalam)

    # Individual scheme details
    scheme = find_scheme(msg)

    if scheme:
        return get_scheme_details(scheme, malayalam)

    # Help
    help_words = [
        "help", "what can you do",
        "options", "menu"
    ]

    if any(word in msg for word in help_words):

        return (
            "I can help you with:\n\n"
            "1. Ayushman Bharat (PMJAY)\n"
            "2. PMJJBY - Life Insurance\n"
            "3. PMSBY - Accident Insurance\n"
            "4. PMFBY - Crop Insurance\n"
            "5. APY - Pension Scheme\n\n"
            "6. Scheme Comparison\n\n"
            "Example: Compare PMJJBY and PMSBY."
        )

    # Unknown question
    if malayalam:
        return (
            "ക്ഷമിക്കണം, ചോദ്യം മനസ്സിലായില്ല. 😊\n\n"
            "ഒരു ഇൻഷുറൻസ് പദ്ധതിയുടെ പേര് ചോദിക്കുകയോ "
            "രണ്ട് പദ്ധതികൾ താരതമ്യം ചെയ്യുകയോ ചെയ്യാം."
        )

    return (
        "Sorry, I couldn't understand your question. 😊\n\n"
        "Try asking about:\n"
        "• Health Insurance\n"
        "• Life Insurance\n"
        "• Accident Insurance\n"
        "• Crop Insurance\n"
        "• Pension Schemes\n\n"
        "Example: Compare PMJJBY and PMSBY."
    )
