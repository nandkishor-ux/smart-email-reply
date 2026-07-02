import streamlit as st
from transformers import pipeline

st.set_page_config(
    page_title="Smart Email Reply",
    page_icon=" ",
    layout="centered"
)

intent_keywords = {
    "meeting_request": ["meet", "meeting", "schedule", "call", "discuss", "appointment", "conference", "available", "calendar", "zoom", "catch up", "sync", "invite", "slot", "reschedule", "agenda"],
    "complaint": ["issue", "problem", "error", "wrong", "complaint", "urgent", "fix", "broken", "failed", "mistake", "bug", "crash", "delay", "disappointed", "frustrated"],
    "appreciation": ["thank", "thanks", "appreciate", "grateful", "excellent", "great job", "well done", "amazing", "fantastic", "outstanding", "kudos", "wonderful"],
    "apology": ["sorry", "apology", "apologize", "regret", "forgive", "excuse", "pardon", "fault", "inconvenience", "missed", "delayed"],
    "information_request": ["please", "could", "would", "request", "need", "send", "provide", "share", "update", "status", "let me know", "inform", "clarify", "confirm"],
    "greeting": ["hello", "hi", "hey", "good morning", "good afternoon", "good evening", "hope you", "greetings", "dear", "how are you"],
    "farewell": ["goodbye", "bye", "take care", "see you", "talk soon", "best regards", "warm regards", "sincerely", "cheers", "looking forward"],
}

def detect_intent(text):
    text = text.lower()
    for intent, keywords in intent_keywords.items():
        for keyword in keywords:
            if keyword in text:
                return intent
    return "general"

@st.cache_resource
def load_sentiment_model():
    return pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english",
        truncation=True,
        max_length=512
    )

def generate_reply(intent, sentiment):
    templates = {
        ("meeting_request", "POSITIVE"): ["Thank you for reaching out! I'd be happy to meet. Please let me know a convenient time and I'll confirm the appointment.", "Sure, I'm available to meet. Could you please share your preferred time slot so we can schedule accordingly?", "Great! I'd love to connect. Let's set up a meeting — please suggest a few time slots that work for you."],
        ("meeting_request", "NEGATIVE"): ["Thank you for your message. I understand your concern and would like to discuss this further. Please let me know a suitable time to connect.", "I appreciate you reaching out. Let's schedule a call to address this — please share your availability.", "I'd like to resolve this matter at the earliest. Could we set up a meeting? Please suggest a convenient time."],
        ("complaint", "NEGATIVE"): ["I sincerely apologize for the inconvenience caused. We are looking into this matter and will get back to you shortly.", "Thank you for bringing this to our attention. I'm sorry for the trouble and will ensure this is resolved immediately.", "We deeply regret the issue you've faced. Our team is working on it and you will hear from us within 24 hours."],
        ("complaint", "POSITIVE"): ["Thank you for your feedback! We're glad you reached out and will make sure to address your concern promptly.", "We appreciate you letting us know. We'll look into this and get back to you as soon as possible.", "Thanks for sharing this with us. We'll take the necessary steps to ensure a better experience going forward."],
        ("appreciation", "POSITIVE"): ["Thank you so much! It was a pleasure working with you and I truly appreciate your kind words.", "Many thanks! Your appreciation means a lot to us. We look forward to continuing to work together.", "Thank you for the kind feedback! We're glad we could help and hope to assist you again in the future."],
        ("appreciation", "NEGATIVE"): ["Thank you for your message. We're sorry if we fell short of your expectations and will strive to do better.", "We appreciate your feedback and are committed to improving. Thank you for taking the time to share this.", "Thank you for reaching out. We take all feedback seriously and will work to improve our service."],
        ("apology", "NEGATIVE"): ["Thank you for your understanding. I sincerely apologize for any inconvenience and assure you it won't happen again.", "I appreciate your patience. I'm sorry for the trouble caused and will make sure this is corrected immediately.", "Thank you for bringing this to my attention. I apologize for the oversight and will take corrective action right away."],
        ("apology", "POSITIVE"): ["Thank you for being so understanding! I appreciate your patience and will ensure everything is sorted out.", "Your understanding means a lot. I'll make sure to address this promptly. Thank you!", "Thank you for your kind response. I'll take care of this right away and keep you updated."],
        ("information_request", "POSITIVE"): ["Thank you for your inquiry! I'd be happy to provide the information you need. Please find the details below.", "Great question! Here's the information you requested. Please let me know if you need anything else.", "Thanks for reaching out. I'm happy to help — please find the requested details attached."],
        ("information_request", "NEGATIVE"): ["Thank you for your message. I understand your concern and will provide the necessary information as soon as possible.", "I appreciate your patience. I'll look into this and share the relevant details with you shortly.", "Thank you for reaching out. I'll gather the required information and get back to you at the earliest."],
        ("greeting", "POSITIVE"): ["Hello! Thank you for reaching out. Hope you're doing well too. How can I assist you today?", "Hi there! Great to hear from you. Please let me know how I can help.", "Hello! Thanks for your message. I'm doing well — hope the same for you! What can I do for you?"],
        ("greeting", "NEGATIVE"): ["Hello, thank you for reaching out. I'm here to help — please let me know what you need.", "Hi, I received your message. I understand things might not be great right now — how can I assist?", "Hello! Thank you for getting in touch. Please share your concern and I'll do my best to help."],
        ("farewell", "POSITIVE"): ["Thank you! It was great connecting with you. Looking forward to working together again soon!", "Thanks for everything! Wishing you all the best. Do reach out anytime you need assistance.", "It was a pleasure! Take care and hope to hear from you again soon."],
        ("farewell", "NEGATIVE"): ["Thank you for your time. I hope we can resolve any pending matters soon. Take care.", "I appreciate your patience throughout. Wishing you well and hope things improve soon.", "Thank you for reaching out. I hope we can do better next time. Take care!"],
        ("general", "POSITIVE"): ["Thank you for your message! I'll look into this and get back to you as soon as possible.", "Thanks for reaching out. I appreciate you sharing this and will respond promptly.", "Thank you! I've noted your message and will follow up shortly."],
        ("general", "NEGATIVE"): ["Thank you for your message. I understand your concern and will address it as soon as possible.", "I appreciate you reaching out. I'll look into this matter and get back to you shortly.", "Thank you for letting me know. I'll make sure this is handled promptly."],
    }
    key = (intent, sentiment)
    replies = templates.get(key, templates[("general", "POSITIVE")])
    return {"short": replies[0], "formal": replies[1], "detailed": replies[2]}


st.title(" Smart Email Reply Model")
st.markdown("Paste an email below and get **3 instant reply suggestions!**")
st.divider()

email_input = st.text_area(
    " Paste your email here:",
    height=200,
    placeholder="Dear team, I wanted to schedule a meeting to discuss..."
)

if st.button(" Generate Replies", use_container_width=True):
    if not email_input.strip():
        st.warning("Please paste an email first!")
    else:
        with st.spinner("Analyzing email..."):
            intent = detect_intent(email_input)
            sentiment_model = load_sentiment_model()
            sentiment = sentiment_model(email_input[:512])[0]['label']
            replies = generate_reply(intent, sentiment)

        st.divider()

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Intent", intent.replace("_", " ").title())
        with col2:
            color = " " if sentiment == "POSITIVE" else ""
            st.metric(" Sentiment", f"{color} {sentiment}")

        st.divider()

        st.subheader(" Reply Suggestions")

        st.markdown("** Short Reply**")
        st.info(replies['short'])

        st.markdown("** Formal Reply**")
        st.success(replies['formal'])

        st.markdown("** Detailed Reply**")
        st.warning(replies['detailed'])