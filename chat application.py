import datetime
import webbrowser

print("Assistant Started")
print("Type your command (hello / time / date / search / exit)")

while True:
    command = input("You: ").lower()

    if command == "hello":
        print("Assistant: Hello! How can I help you?")

    elif command == "time":
        time = datetime.datetime.now().strftime("%I:%M %p")
        print("Assistant: The time is", time)

    elif command == "date":
        date = datetime.datetime.now().strftime("%d %B %Y")
        print("Assistant: Today's date is", date)

    elif command == "search":
        query = input("What should I search for? ")
        webbrowser.open("https://www.google.com/search?q=" + query)
        print("Assistant: Searching for", query)

    elif command == "exit":
        print("Assistant: Goodbye!")
        break

    else:
        print("Assistant: Sorry, I don't understand that command.")
