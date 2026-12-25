import streamlit as st
import requests
import html

# Page configuration
st.set_page_config(
    page_title="LinguaAI - Language Translator",
    page_icon="🌍",
    layout="centered"
)

# Custom styling
st.markdown("""
<style>
.main {
    background-color: #f7f8fc;
}

.title {
    text-align: center;
    color: #4F46E5;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
}

.stButton > button {
    background-color: #4F46E5;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #3730A3;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="title">🌍 LinguaAI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Smart Language Translation Tool</div>',
    unsafe_allow_html=True
)

st.write("")
st.divider()

# Supported languages
languages = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Hindi": "hi",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Turkish": "tr",
    "Italian": "it"
}

# Language selection
st.subheader("Choose Languages")

col1, col2 = st.columns(2)

with col1:
    source = st.selectbox(
        "Translate From",
        list(languages.keys())
    )

with col2:
    target = st.selectbox(
        "Translate To",
        list(languages.keys()),
        index=1
    )

# Text input
st.subheader("Enter Your Text")

user_text = st.text_area(
    "Your text",
    placeholder="Type or paste your text here...",
    height=150,
    label_visibility="collapsed"
)

# Translation function
def translate_text(text, source_code, target_code):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_code}|{target_code}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise ValueError(
            data.get("responseDetails", "Translation failed")
        )

    return html.unescape(
        data["responseData"]["translatedText"]
    )

# Translate button
if st.button("🌐 Translate Now"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    elif source == target:
        st.warning("Please select different languages.")

    else:
        try:
            with st.spinner("Translating your text..."):

                result = translate_text(
                    user_text,
                    languages[source],
                    languages[target]
                )

            st.success("Translation completed!")

            st.divider()

            st.subheader("Translated Text")

            # Built-in copy control
            st.code(result, language=None)

        except requests.exceptions.Timeout:
            st.error("The translation service took too long. Try again.")

        except requests.exceptions.RequestException:
            st.error("Network error. Please check your internet connection.")

        except Exception as e:
            st.error(f"Translation error: {e}")

# Footer
st.divider()

st.markdown(
    "<center>Built with Python and Streamlit | LinguaAI</center>",
    unsafe_allow_html=True
)