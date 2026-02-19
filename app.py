import streamlit as st
import pickle
from nltk.corpus import stopwords
import nltk
from nltk.stem.porter import PorterStemmer
import string

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt_tab')

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

ps = PorterStemmer()

def transform_text(text):
    """
    Transform input text using the same preprocessing as training data
    """
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = [i for i in text if i.isalnum()]
    text = y[:]
    y.clear()
    for i in text:
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)
    text = y[:]
    y.clear()
    for i in text:
        y.append(ps.stem(i))
    return " ".join(y)



try:
    model = pickle.load(open('spam_model.pkl', 'rb'))
except FileNotFoundError:
    st.error("⚠️ Model file 'spam_model.pkl' not found! Please run the Jupyter notebook first to generate the model.")
    st.stop()


st.set_page_config(
    page_title="Spam Classifier",
    page_icon="📧",
    layout="centered",
    initial_sidebar_state="expanded"
)


st.markdown("""
    <style>
    .stTitle {
        color: #1f77b4;
        text-align: center;
    }
    .spam-result {
        font-size: 2em;
        font-weight: bold;
        text-align: center;
        padding: 20px;
        border-radius: 10px;
    }
    .spam {
        background-color: #ffcccc;
        color: #cc0000;
    }
    .not-spam {
        background-color: #ccffcc;
        color: #00cc00;
    }
    </style>
""", unsafe_allow_html=True)


st.title("📧 Email/SMS Spam Classifier")


with st.sidebar:
    st.header("ℹ️ About")
    st.info("""
    This app uses machine learning to classify messages as:
    - **SPAM**: Unwanted or malicious messages
    - **NOT SPAM**: Legitimate messages (Ham)
    
    The model was trained on 5,572 real SMS/Email messages.
    """)
    
    st.header("📊 Model Details")
    st.write("""
    - **Algorithm**: Multinomial Naive Bayes
    - **Feature Extraction**: TF-IDF Vectorizer
    - **Preprocessing**: NLTK with stemming
    - **Version**: 1.0
    """)
    
    st.header("🎯 Tips for Best Results")
    st.write("""
    1. Enter complete messages for better accuracy
    2. The model works best with English text
    3. Misspellings and slang may affect accuracy
    """)


st.markdown("---")
st.subheader("Enter your message below:")


input_sms = st.text_area(
    "Message to classify:",
    placeholder="Type your SMS or email message here...",
    height=120
)


col1, col2, col3 = st.columns([1, 1, 1])

with col2:
    if st.button("🔍 Predict", use_container_width=True):
        if input_sms.strip():
            
            with st.spinner("Processing..."):
                
                result = model.predict([input_sms])[0]
                
               
                if hasattr(model, 'predict_proba'):
                    probability = model.predict_proba([input_sms])[0]
                    confidence = max(probability) * 100
                else:
                    confidence = None
                
                st.markdown("---")
                
               
                if result == 1:
                    st.markdown(
                        '<div class="spam-result spam">🚨 SPAM MESSAGE 🚨</div>',
                        unsafe_allow_html=True
                    )
                    st.error("This message appears to be spam!")
                    if confidence:
                        st.metric("Confidence", f"{confidence:.2f}%")
                else:
                    st.markdown(
                        '<div class="spam-result not-spam">✅ NOT SPAM ✅</div>',
                        unsafe_allow_html=True
                    )
                    st.success("This message appears to be legitimate!")
                    if confidence:
                        st.metric("Confidence", f"{confidence:.2f}%")
                
                
                with st.expander("👀 View processed text"):
                    processed = transform_text(input_sms)
                    st.code(processed, language="text")
        else:
            st.warning("⚠️ Please enter a message to classify")


st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p style='color: gray; font-size: 0.85em'>
        Spam Classifier v1.0 | 
        <a href='https://github.com'>GitHub</a> | 
        Powered by Streamlit & Scikit-learn
    </p>
</div>
""", unsafe_allow_html=True)


if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []


if st.checkbox("📜 Show prediction history"):
    st.subheader("Previous Predictions")
    if st.session_state.prediction_history:
        for i, (msg, pred) in enumerate(st.session_state.prediction_history[-5:], 1):
            status = "🚨 SPAM" if pred == 1 else "✅ HAM"
            st.write(f"{i}. [{status}] {msg[:50]}...")
    else:
        st.info("No predictions yet")
