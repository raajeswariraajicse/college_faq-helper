print("Hello! I am the college helper. Type bye to stop")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    elif "library" in question:
        print("Bot: The library is open from 9 AM to 5 PM.")

    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")

    else:
        print("Bot: I do not know. Please contact the office.")