from bot_logic import recommend_hotel, answer_faq

print("Hello! 👋 Welcome to the Tajikistan Tour Assistant.")
print("I can help you choose hotels and answer basic questions.\n")

while True:
    user_input = input("How can I help you? (ask or type 'exit'): ")

    if user_input.lower() == "exit":
        print("Goodbye! Have a wonderful day! 🌟")
        break

    if any(w in user_input.lower() for w in ["hotel", "stay", "trip"]):
        city = input("Which city would you like to visit? (Dushanbe / Khujand / Khorog / Kulob): ")
        days = input("How many days will you stay?: ")
        budget = int(input("What is your budget per night (USD)?: "))

        results = recommend_hotel(city, budget)

        if not results:
            print("Sorry, I couldn't find hotels in your budget.\n")
        else:
            print("\nHere are some options you may like:\n")
            for h in results:
                print(f"- {h['name']} | ${h['price']} per night | Rating: {h['rating']}⭐ | {h['type']}")
            print("\n")

    else:
        answer = answer_faq(user_input)
        print(answer + "\n")
