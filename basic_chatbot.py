from difflib import get_close_matches
responses={
    "hello": "Hi there! How can I assist You?",
    "hi": "Hello! how can I help you today?",
    "how are you": "I'm fine, thank you! what about you?",
    "bye": "Goodbye! see you later.",
    "what is your name": "I'm ChatBuddy, your virtual assistant. How can I help you?",
    "who created you": "I was created by a Python enthusiast!",
    "thank you": "You're welcome!",
    "thanks": "Glad to help!",
    "nice": "Thank you! what else can I do for you?",
    "what can you do": "I can chat with you and answer basic questions.",
    "tell me a joke": "Why don’t scientists trust atoms? Because they make up everything!",
    "good morning": "Good morning! Have a great day!",
    "love you": "I appreciate your kindness!",
    "good night": "Good night! Sleep well.",
    "what is ai": "AI stands for Artificial Intelligence.",
    "what is python": "Python is a programming language that's easy to learn.",
    "help": "Sure! Ask me anything simple.",
    "i love you": "That's sweet! I appreciate you!",
    "are you real": "I’m real in this chat, not in the physical world.",  
    "where are you from": "I live inside your computer!",
    "tell me a fact": "Did you know honey never spoils?",
    "exit": "Okay, see you later!",
    "bye" :"Goodbye!",
    "what's up": "Not much, just chatting with you!",
    "how old are you": "I don't have an age like humans do.",
}
inputs=list(responses.keys())
print("ChatBuddy: Hello! I'm ChatBuddy. Type 'exit' or 'bye' to end the chat.")
while True:
    user_input = input("You: ").lower()
    if user_input=="exit" or user_input=="bye":
        print("Bot:", responses["exit"])
        break
    match=get_close_matches(user_input, inputs, n=1, cutoff=0.6)
    if match:
        guess = match[0]
        print(f"Bot: {responses[guess]}")
    else:
        print("Bot: Sorry, I didn't understand that. Try again.")