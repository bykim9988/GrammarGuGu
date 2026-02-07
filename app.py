import streamlit as st
import google.generativeai as genai

# --- Page Configuration ---
st.set_page_config(
    page_title="Grammar Guru | AI English Tutor",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- Custom Styling ---
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .sidebar .sidebar-content {
        background-image: linear-gradient(#2e7d32,#1b5e20);
        color: white;
    }
    .css-1d391kg {
        background-color: #ffffff;
        padding: 2rem;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    h1 {
        color: #1b5e20;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Sidebar: API Key Configuration ---
with st.sidebar:
    st.title("⚙️ Settings")
    api_key = st.text_input("Gemini API Key", type="password", placeholder="Enter your API key here...")
    st.info("Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)")
    
    st.divider()
    st.markdown("### About Grammar Guru")
    st.write("Your AI-powered companion for mastering English grammar using Gemini 3 Flash.")

# --- Gemini Model Initialization ---
def get_gemini_response(prompt, template=""):
    if not api_key:
        st.error("Please enter your Gemini API Key in the sidebar.")
        return None
    
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-3-flash-preview')
        full_prompt = f"{template}\n\nUser Input: {prompt}" if template else prompt
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        st.error(f"Error: {e}")
        return None

# --- Main UI ---
st.title("📝 Grammar Guru")
st.subheader("Master English Grammar with Gemini AI")

tab1, tab2, tab3 = st.tabs(["🔍 Grammar Check", "📘 Grammar Tutor", "✍️ Practice Zone"])

# --- Tab 1: Grammar Check ---
with tab1:
    st.header("Check Your Grammar")
    user_text = st.text_area("Enter text to check:", placeholder="He go to school every day.")
    
    if st.button("Correct & Explain"):
        if user_text:
            with st.spinner("Analyzing..."):
                template = """
                Role: You are a professional English editor and grammar teacher.
                Task: Correct the following text for grammar, punctuation, and usage. 
                Provide:
                1. Corrected version.
                2. A list of specific changes with brief explanations.
                3. Tips for improvement.
                Format the response clearly using Markdown.
                """
                response = get_gemini_response(user_text, template)
                if response:
                    st.markdown("### Correction Result")
                    st.markdown(response)
        else:
            st.warning("Please enter some text.")

# --- Tab 2: Grammar Tutor ---
with tab2:
    st.header("Learn Grammar Topics")
    topic = st.text_input("What would you like to learn?", placeholder="e.g., Present Perfect vs Past Simple")
    
    if st.button("Explain Topic"):
        if topic:
            with st.spinner("Preparing lesson..."):
                template = """
                Role: You are an encouraging and clear English grammar teacher.
                Task: Explain the requested grammar topic in detail.
                Provide:
                1. Definition and usage.
                2. Clear examples.
                3. Common mistakes to avoid.
                Keep the tone helpful and easy to understand.
                """
                response = get_gemini_response(topic, template)
                if response:
                    st.markdown(f"### Learning: {topic}")
                    st.markdown(response)
        else:
            st.warning("Please enter a topic.")

# --- Tab 3: Practice Zone ---
with tab3:
    st.header("Practice Makes Perfect")
    level = st.selectbox("Select your level:", ["Beginner", "Intermediate", "Advanced"])
    practice_type = st.selectbox("Select practice type:", ["Fill in the blanks", "Error correction", "Sentence transformation"])
    
    if st.button("Generate Exercises"):
        with st.spinner("Creating practice session..."):
            template = f"""
            Role: You are an English language test creator.
            Task: Create 5 practice exercises for a {level} level student focused on {practice_type}.
            Provide:
            1. The exercises.
            2. An answer key (hidden or at the bottom).
            Ensure the exercises are relevant and challenging for the selected level.
            """
            response = get_gemini_response(f"Level: {level}, Type: {practice_type}", template)
            if response:
                st.markdown("### Practice Exercises")
                st.markdown(response)

# --- Footer ---
st.divider()
st.caption("Powered by Google Gemini 3 Flash & Streamlit")
