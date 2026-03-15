import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# This list stores the entire conversation history
messages = []

# Start conversation loop
while True:

    # Take user input
    user_input = input("You: ")

    # Exit condition
    if user_input.lower() == "exit":
        print("Chat ended")
        break

    # Add user message to conversation history
    messages.append({
        "role": "user",
        "content": user_input
    })

    # Send full conversation to model
    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        # Pass entire history so model remembers context
        messages=messages
    )

    # Extract assistant response
    reply = response.choices[0].message.content

    # Add assistant response to history
    messages.append({
        "role": "assistant",
        "content": reply
    })

    # Print response
    print("Bot:", reply)