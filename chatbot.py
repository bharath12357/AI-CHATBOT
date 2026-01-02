import datetime

# Store conversation memory
conversation_history = []

# Expanded knowledge base
knowledge_base = {
    # Greetings
    "hi": "Hi there! How can I help you?",
    "hello": "Hello! How can I assist you?",
    "hey": "Hey! What can I do for you?",
    "good morning": "Good morning! Hope you have a great day.",
    "good evening": "Good evening! How may I help you?",

    # General questions
    "how are you": "I'm doing well, thanks for asking!",
    "who are you": "I am an advanced offline AI chatbot.",
    "who created you": "I was created by BHARATH as an advanced offline chatbot project.",
    "what can you do": "I can answer questions related to AI, Python, Cloud, and programming basics.",

    # AI & ML
    "what is ai": "AI stands for Artificial Intelligence. It allows machines to think and learn.",
    "types of ai": "The types of AI are Narrow AI, General AI, and Super AI.",
    "what is machine learning": "Machine Learning is a subset of AI that enables systems to learn from data.",
    "what is deep learning": "Deep Learning is a part of machine learning that uses neural networks.",

    # Programming
    "what is programming": "Programming is the process of writing instructions for a computer.",
    "what is python": "Python is a popular programming language used in AI, web, and data science.",
    "features of python": "Python is easy to learn, readable, and supports multiple paradigms.",
    "what is java": "Java is an object-oriented programming language used for enterprise applications.",
    "difference between python and java": "Python is simpler and dynamic, while Java is compiled and strongly typed.",

    # Data & DB
    "what is database": "A database is an organized collection of data.",
    "what is sql": "SQL is a language used to manage and query databases.",
    "what is nosql": "NoSQL databases store unstructured or semi-structured data.",

    # Cloud Computing
    "what is cloud computing": "Cloud computing delivers computing services over the internet.",
    "types of cloud": "The types of cloud are Public, Private, and Hybrid.",
    "what is iaas": "IaaS provides virtualized computing resources over the internet.",
    "what is paas": "PaaS provides a platform to develop and deploy applications.",
    "what is saas": "SaaS provides software applications over the internet.",

    # Career
    "what is software engineering": "Software engineering is the process of designing and developing software.",
    "how to become a software developer": "Learn programming, build projects, and practice problem solving.",
    "what is full stack development": "Full stack development involves both frontend and backend development.",

    # Misc
    "thank you": "You're welcome!",
    "thanks": "Happy to help!",
    "bye": "exit",
    "exit": "exit"
}

def get_time():
    return datetime.datetime.now().strftime("%H:%M:%S")

def get_date():
    return datetime.date.today().strftime("%d-%m-%Y")

def chatbot_response(user_input):
    user_input = user_input.lower().strip()
    conversation_history.append(user_input)

    # Exit condition
    if user_input in ["bye", "exit", "quit"]:
        return "exit"

    # Exact match
    if user_input in knowledge_base:
        return knowledge_base[user_input]

    # Time and date
    if "time" in user_input:
        return f"The current time is {get_time()}"

    if "date" in user_input:
        return f"Today's date is {get_date()}"

    # Memory-based
    if "what did i ask" in user_input:
        if len(conversation_history) > 1:
            return f"You previously asked: {conversation_history[-2]}"
        else:
            return "This is your first question."

    return "Sorry, I am still learning. Please try another question."

def run_chatbot():
    print("======================================")
    print("     ADVANCED OFFLINE AI CHATBOT")
    print("======================================")
    print("Type 'exit' or 'bye' to stop\n")

    while True:
        user = input("You: ")
        reply = chatbot_response(user)

        if reply == "exit":
            print("Bot: Goodbye 👋 Have a nice day!")
            break

        print("Bot:", reply)

# Run chatbot
run_chatbot()
