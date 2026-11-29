import re
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

QA = [
    {"q": "paracetamol", "a": "Paracetamol is a common medicine used to reduce fever and relieve mild pain. Always follow the label or your doctor's advice for how much to take."},
    {"q": "ibuprofen", "a": "Ibuprofen is used for pain, fever and inflammation. It is usually taken with food. Check with a doctor or pharmacist if you have stomach, kidney or heart problems."},
    {"q": "fever", "a": "For a fever,Take rest, if your temperature is higher than 99 degree celsius. See a doctor."},
    {"q": "headache", "a": "Rest, drink water and avoid screens for a while. If headaches are severe or frequent, please consult a doctor."},
    {"q": "cold", "a": "For a common cold, rest, warm fluids and steam inhalation can help. See a doctor if symptoms get worse or last more than a week."},
    {"q": "cough", "a": "Warm water, honey and rest can soothe a mild cough. See a doctor if it lasts more than 2 weeks or comes with breathing trouble."},
    {"q": "antibiotic", "a": "Antibiotics work only against bacteria, not viruses. Take the full course exactly as prescribed, and never take them without a prescription."},
    {"q": "side effect", "a": "Side effects differ by medicine. Read the leaflet in the pack, and contact a doctor or pharmacist if you notice anything unusual."},
    {"q": "missed dose", "a": "If you miss a dose, take it when you remember unless it is almost time for the next one. Never take a double dose. Check the leaflet or ask your pharmacist."},
    {"q": "dosage", "a": "Dosage depends on age, weight and health condition. Please follow the label or your doctor's prescription."},
    {"q": "expired", "a": "Do not use expired medicines. Dispose of them safely, and ask a pharmacy about take-back options."},
    {"q": "store", "a": "Store medicines in a cool, dry place away from direct sunlight and out of reach of children."},
    {"q": "thank", "a": "You're welcome! Stay healthy."},

    
    {"q": "hi", "a": "Hello! I'm PharmaAssist. Ask me about common medicines and health topics."},
    {"q": "hello", "a": "Hello! How can I help you today?"},
    {"q": "hey", "a": "Hi! How can I help you today?"},
]

DEFAULT_REPLY = "Sorry, I don't have an answer for that yet. Please consult a doctor or pharmacist."


def find_answer(message):
    text = message.lower().strip()
    for item in QA:
        if re.search(r"\b" + re.escape(item["q"].lower()), text):
            return item["a"]
    return DEFAULT_REPLY


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat")
def chat_page():
    return render_template("chat.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    return jsonify({"reply": find_answer(user_message)})


if __name__ == "__main__":
    app.run(debug=True)