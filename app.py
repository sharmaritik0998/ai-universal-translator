import streamlit as st
from translator import translate_text

st.title("AI Universal Translator")

text = st.text_area("Enter text")

languages = {
    "English":"eng_Latn",
    "Hindi":"hin_Deva",
    "French":"fra_Latn",
    "Spanish":"spa_Latn",
    "German":"deu_Latn",
    "Arabic":"arb_Arab",
    "Russian":"rus_Cyrl",
    "Chinese":"zho_Hans",
    "Japanese":"jpn_Jpan"
}

col1,col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("From Language", list(languages.keys()))

with col2:
    target_lang = st.selectbox("To Language", list(languages.keys()))

if st.button("Translate"):

    if text.strip() and source_lang != target_lang:

        result = translate_text(
            text,
            languages[source_lang],
            languages[target_lang]
        )

        st.subheader("Translated Text")
        st.success(result)

    else:
        st.warning("Enter text and choose different languages")
