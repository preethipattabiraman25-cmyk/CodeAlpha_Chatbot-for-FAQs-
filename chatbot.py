
from similarity import find_best_match


def get_chatbot_response(user_message):

    # Check for empty input
    if not user_message or not user_message.strip():
        return "Please enter a question."

    # Handle greetings
    greetings = ["hi", "hello", "hey", "good morning", "good evening"]

    if user_message.lower().strip() in greetings:
        return "Hello! Welcome to College FAQ Chatbot. How can I help you today?"

    # Find the best matching FAQ
    result = find_best_match(user_message)

    # Return the chatbot answer
    return result["answer"]


# Test chatbot response
if __name__ == "__main__":

    print("Welcome to College FAQ Chatbot!")
    print("Type 'exit' to stop.")

    while True:

        user_message = input("\nYou: ")

        if user_message.lower().strip() == "exit":
            print("Bot: Thank you for using College FAQ Chatbot!")
            break

        response = get_chatbot_response(user_message)

        print("Bot:", response)
