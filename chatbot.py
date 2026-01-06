import json
import os
import pyttsx3
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

KNOWLEDGE_FILE = "knowledge.json"

# ------------------ VOICE ENGINE ------------------
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ------------------ LOAD KNOWLEDGE ------------------
def load_knowledge():
    if not os.path.exists(KNOWLEDGE_FILE):
        return {}
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return {}

# ------------------ SAVE KNOWLEDGE ------------------
def save_knowledge(data):
    with open(KNOWLEDGE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

# ------------------ ML RESPONSE ENGINE ------------------
def get_ml_response(user_input, knowledge):
    questions = list(knowledge.keys())
    answers = list(knowledge.values())

    if not questions:
        return None

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(questions + [user_input])

    similarity = cosine_similarity(vectors[-1], vectors[:-1])
    best_match_index = similarity.argmax()
    confidence = similarity[0][best_match_index]

    if confidence > 0.35:
        return answers[best_match_index]
    else:
        return None

# ------------------ CHATBOT LOOP ------------------
def chat():
    knowledge = load_knowledge()

    print("\nSELF-LEARNING AI CHATBOT (AI + ML + POLITICS + GA)")
    speak("Hi Bharath how are you. I am ready to answer your questions.")

    while True:
        user_input = input("\nYou: ").strip().lower()

        if user_input in ["exit", "quit", "bye"]:
            speak("Goodbye Bharath. Have a great day.")
            print("AI: Goodbye!")
            break

        response = get_ml_response(user_input, knowledge)

        if response:
            print("AI:", response)
            speak(response)
        else:
            print("AI: I don't have this knowledge yet.")
            speak("I don't know this yet. Please teach me.")
            new_answer = input("Teach me: ").strip()

            if new_answer:
                knowledge[user_input] = new_answer
                save_knowledge(knowledge)
                print("AI: Thank you. I have learned a new fact.")
                speak("Thank you. I have learned a new fact.")

# ------------------ RUN ------------------
if __name__ == "__main__":
    chat()
