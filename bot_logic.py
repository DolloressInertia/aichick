from hotel_data import hotels

def recommend_hotel(city, budget):
    city = city.lower()
    if city not in hotels:
        return None

    filtered = [h for h in hotels[city] if h["price"] <= budget]
    return filtered

def answer_faq(question):
    q = question.lower()

    if "transfer" in q:
        return "Yes, we can arrange airport transfer upon request."
    if "online" in q or "payment" in q:
        return "Yes, most hotels support online payment."
    if "cities" in q or "location" in q:
        return "We currently operate in Dushanbe, Khujand, Khorog and Kulob."
    if "contact" in q:
        return "You can contact us anytime via email or WhatsApp."

    return "I'm not sure about that yet, but I'm learning more every day!"


def get_response(user_input):
    user_input = user_input.lower()

    hotel_keywords = ["hotel", "hotels", "find a hotel", "book hotel", "hotel booking", "stay", "room", "accommodation"]

    if any(keyword in user_input for keyword in hotel_keywords):
        return "Of course! I can help you find a hotel. First, please tell me the city."

    # далее твои другие if
    # ...
    return "Sorry, I didn't quite understand that. Could you rephrase?"
