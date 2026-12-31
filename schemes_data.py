# schemes_data.py
# InsureFind - Database
# Chatbot + Dashboard + Charts - ellarum ee oru file il ninnu data edukkum

SCHEMES = [
    {
        "id": "pmjay",
        "name": "Ayushman Bharat - PMJAY",
        "category": "Health",
        "premium": "Free",
        "coverage": "Rs 5 Lakh / Family / Year",
        "min_age": 0,
        "max_age": 100,
        "benefits_en": "Free cashless treatment in govt and empanelled private hospitals.",
        "benefits_ml": "Sarkar and swakarya aashupathrikalil saujanya chikitsa.",
        "documents": "Aadhaar, Ration Card",
        "link": "https://pmjay.gov.in"
    },
    {
        "id": "pmjjby",
        "name": "PM Jeevan Jyoti Bima - PMJJBY",
        "category": "Life",
        "premium": "Rs 436 / Year",
        "coverage": "Rs 2 Lakh",
        "min_age": 18,
        "max_age": 50,
        "benefits_en": "Rs 2 Lakh life cover on death.",
        "benefits_ml": "Maranappedal Rs 2 Lakh kudumbathinu.",
        "documents": "Aadhaar, Bank Account",
        "link": "https://jansuraksha.gov.in"
    },
    {
        "id": "pmsby",
        "name": "PM Suraksha Bima - PMSBY",
        "category": "Accident",
        "premium": "Rs 20 / Year",
        "coverage": "Rs 2 Lakh",
        "min_age": 18,
        "max_age": 70,
        "benefits_en": "Rs 2 Lakh cover for accidental death and disability.",
        "benefits_ml": "Apakada maranam / vaikallyam undayal Rs 2 Lakh.",
        "documents": "Aadhaar, Bank Account",
        "link": "https://jansuraksha.gov.in"
    },
    {
        "id": "pmfby",
        "name": "PM Fasal Bima - PMFBY",
        "category": "Crop",
        "premium": "1.5% - 2% of Sum Insured",
        "coverage": "Full Crop Loss Cover",
        "min_age": 18,
        "max_age": 100,
        "benefits_en": "Covers crop loss due to flood, drought, pest attack.",
        "benefits_ml": "Vellappokkam, varalcha, keedabadha moolamulla vilanashathinu pariraksha.",
        "documents": "Aadhaar, Land Records, Bank Account",
        "link": "https://pmfby.gov.in"
    },
    {
        "id": "apy",
        "name": "Atal Pension Yojana - APY",
        "category": "Pension",
        "premium": "Rs 42 - Rs 1454 / Month",
        "coverage": "Rs 1000 - Rs 5000 Monthly Pension",
        "min_age": 18,
        "max_age": 40,
        "benefits_en": "Guaranteed monthly pension after 60.",
        "benefits_ml": "60 vayasinu shesham urappaya prathimasa pension.",
        "documents": "Aadhaar, Bank Account",
        "link": "https://npscra.nsdl.co.in"
    },
    {
        "id": "ssy",
        "name": "Sukanya Samriddhi Yojana - SSY",
        "category": "Girl Child",
        "premium": "Rs 250 - Rs 1.5 Lakh / Year",
        "coverage": "8.2% Interest, Tax Free",
        "min_age": 0,
        "max_age": 10,
        "benefits_en": "Best savings for girl child education and marriage.",
        "benefits_ml": "Penkuttiyude vidyabhyasathinum vivahathinum ettavum nalla sambadyam.",
        "documents": "Birth Certificate, Aadhaar",
        "link": "https://www.nsiindia.gov.in"
    },
]

# Helper functions - Teammates nu vendi
# Dashboard / Charts inu ee functions use cheyyam

def get_all_schemes():
    return SCHEMES

def get_scheme_by_id(scheme_id):
    for s in SCHEMES:
        if s["id"] == scheme_id:
            return s
    return None

def get_scheme_by_category(category):
    for s in SCHEMES:
        if s["category"].lower() == category.lower():
            return s
    if category.lower() == "girl":
        return get_scheme_by_id("ssy")
    return None

def get_schemes_by_age(age):
    result = []
    for s in SCHEMES:
        if s["min_age"] <= age <= s["max_age"]:
            result.append(s)
    return result
