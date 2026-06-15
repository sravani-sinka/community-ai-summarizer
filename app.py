import streamlit as st
import anthropic

# Configure the web page layout
st.set_page_config(page_title="Community Document Assistant", layout="centered")

st.title("📄 Public Interest Document Summarizer")
st.write("Translate complex, long announcements, reports, or guidelines into clear, accessible language.")

st.markdown("---")

# Secure sidebar for API configuration
st.sidebar.header("Configuration")
api_key = st.sidebar.text_input("Enter Anthropic API Key", type="password", help="Your key remains secure and is never stored permanently.")

st.sidebar.markdown("""
### How to use:
1. Enter your Anthropic API key.
2. Paste your long text document.
3. Select your target audience.
4. Click generate to get a simplified layout.
""")

# Main user input area
uploaded_text = st.text_area("Paste the public document or report text here:", height=300, placeholder="Paste paragraphs here...")
audience = st.selectbox("Select target audience format:", [
    "General Public (Plain Language / No Jargon)", 
    "Students / Early Career (Actionable & Educational)", 
    "Quick Executive Summary (Key Bullet Points Only)"
])

if st.button("Generate Accessible Summary", type="primary"):
    if not api_key:
        st.error("⚠️ Please input your Anthropic API key in the left sidebar to proceed.")
    elif not uploaded_text:
        st.warning("⚠️ Please paste some text content into the box before generating.")
    else:
        with st.spinner("Claude is analyzing and simplifying the document..."):
            try:
                # Initialize the Anthropic client using the provided key
                client = anthropic.Anthropic(api_key=api_key)
                
                # Construct a specific systemic prompt ensuring plain text delivery
                prompt = f"You are a dedicated civic technology assistant. Your goal is to maximize information accessibility. Please take the following text and translate/summarize it specifically formatted for a '{audience}' audience. Eliminate overly dense administrative jargon or legal complexities while keeping all core facts accurate. \n\nText to analyze:\n{uploaded_text}"
                
                # Call the Claude model
                message = client.messages.create(
                    model="claude-3-5-sonnet-20240620",
                    max_tokens=1500,
                    messages=[{"role": "user", "content": prompt}]
                )
                
                st.success("✨ Summary Generated Successfully!")
                st.markdown("### Output Summary:")
                st.write(message.content[0].text)
                
            except Exception as e:
                st.error(f"An error occurred while communicating with the AI model: {e}")
