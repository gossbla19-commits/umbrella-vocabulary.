
import streamlit as st
import json
import os
import random
from gtts import gTTS
from io import BytesIO

st.set_page_config(
    page_title="My English Vocabulary",
    page_icon="📚"
)

FILE = "vocabulary.json"

def load_words():
    if os.path.exists(FILE):
        with open(FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []

def save_words():
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(words, file, indent=4)

words = load_words()

st.title("📚 English Vocabulary Learning")
st.write("Learn new words, practice pronunciation, and improve your English!")

menu = st.sidebar.selectbox(
    "Choose an activity",
    ["Study Vocabulary", "Add New Word", "View All Words", "Search Words", "Delete Word"]
)

if menu == "Study Vocabulary":
    st.header("Practice Your Vocabulary")

    if words:
        if "current_word" not in st.session_state:
            st.session_state.current_word = random.choice(words)

        card = st.session_state.current_word

        st.subheader(card["word"])
        st.write("**Pronunciation:**", card["pronunciation"])

        if st.button("Show Meaning"):
            st.info(card["meaning"])
            for example in card["examples"]:
                st.write("Example:", example)

        if st.button("Hear Pronunciation"):
            audio = BytesIO()
            gTTS(card["word"], lang="en", tld="com").write_to_fp(audio)
            st.audio(audio.getvalue(), format="audio/mp3")

        if st.button("Next Word"):
            st.session_state.current_word = random.choice(words)
            st.rerun()
    else:
        st.info("Add some vocabulary words to get started.")

elif menu == "Add New Word":
    st.header("Add a New Vocabulary Word")

    word = st.text_input("Word")
    meaning = st.text_area("Meaning")
    pronunciation = st.text_input("Pronunciation")
    example1 = st.text_input("Example sentence 1")
    example2 = st.text_input("Example sentence 2")

    if st.button("Save Word"):
        if word.strip() and meaning.strip():
            if any(w["word"].lower() == word.strip().lower() for w in words):
                st.warning("This word already exists.")
            else:
                words.append({
                    "word": word.strip(),
                    "meaning": meaning.strip(),
                    "pronunciation": pronunciation.strip(),
                    "examples": [example1.strip(), example2.strip()]
                })
                save_words()
                st.success("Word saved successfully!")
        else:
            st.warning("Please enter a word and its meaning.")

elif menu == "View All Words":
    st.header("Your Vocabulary")
    for card in words:
        with st.expander(card["word"]):
            st.write("Meaning:", card["meaning"])
            st.write("Pronunciation:", card["pronunciation"])
            for example in card["examples"]:
                st.write("Example:", example)

elif menu == "Search Words":
    st.header("Search Vocabulary")
    query = st.text_input("Enter a word")

    for card in words:
        if query.lower() in card["word"].lower():
            st.write("**", card["word"], "**")
            st.write(card["meaning"])

elif menu == "Delete Word":
    st.header("Delete Vocabulary")

    if words:
        selected = st.selectbox(
            "Choose a word",
            [card["word"] for card in words]
        )

        if st.button("Delete Selected Word"):
            words[:] = [
                card for card in words
                if card["word"] != selected
            ]
            save_words()
            st.success("Word deleted!")
            st.rerun()
    else:
        st.info("There are no words to delete.")
