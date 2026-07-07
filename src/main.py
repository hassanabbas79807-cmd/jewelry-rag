from chatbot import get_chatbot_response


def main() -> None:
    print("Jewelry Assistant")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("Customer: ")

        if question.lower() == "quit":
            print("\nGoodbye!")
            break

        response = get_chatbot_response(question)

        print(f"\nAssistant: {response}\n")


if __name__ == "__main__":
    main()