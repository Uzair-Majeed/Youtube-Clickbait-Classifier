import os
import sys
import requests
import streamlit as st

# Import the model loader module
from model_loader import load_clickbait_model, getCapRatio, getBuzzWords

# Page configuration
st.set_page_config(
    page_title="YouTube Clickbait Classifier",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Load the custom CSS for styling
st.markdown("""
<style>
/* Import Outfit Google Font */
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');

/* Apply font family to entire app */
html, body, [class*="css"], .stMarkdown, p, div, label, span, input {
    font-family: 'Outfit', sans-serif !important;
}

/* App Background Styling */
.stApp {
    background: radial-gradient(circle at 50% 10%, #1e1b4b, #09090e);
    color: #f1f5f9;
}

/* Header */
.main-title {
    font-size: 42px;
    font-weight: 700;
    text-align: center;
    background: linear-gradient(135deg, #a78bfa 0%, #6366f1 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-top: 15px;
    margin-bottom: 5px;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 16px;
    color: #94a3b8;
    text-align: center;
    margin-bottom: 35px;
    font-weight: 300;
}

/* Glassmorphic Container Card */
.glass-card {
    background: rgba(15, 23, 42, 0.45);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 30px;
    margin-bottom: 25px;
    box-shadow: 0 15px 35px 0 rgba(0, 0, 0, 0.5);
}

/* Column titles */
.column-title {
    font-size: 20px;
    font-weight: 600;
    color: #a78bfa;
    margin-bottom: 18px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    padding-bottom: 8px;
}

/* Status Banners */
.clickbait-banner {
    background: linear-gradient(135deg, #ef4444 0%, #991b1b 100%);
    border-left: 6px solid #f87171;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 25px;
    box-shadow: 0 10px 25px rgba(239, 68, 68, 0.2);
}

.legitimate-banner {
    background: linear-gradient(135deg, #10b981 0%, #065f46 100%);
    border-left: 6px solid #34d399;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 25px;
    box-shadow: 0 10px 25px rgba(16, 185, 129, 0.2);
}

/* Custom Titles inside banners */
.banner-title {
    font-size: 22px;
    font-weight: 700;
    margin: 0;
    color: white !important;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.banner-subtitle {
    font-size: 15px;
    font-weight: 400;
    margin-top: 8px;
    color: rgba(248, 250, 252, 0.95) !important;
}

/* Custom probability meter */
.meter-container {
    background: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 10px;
    height: 24px;
    width: 100%;
    margin-top: 10px;
    margin-bottom: 25px;
    overflow: hidden;
    position: relative;
}

.meter-fill {
    height: 100%;
    border-radius: 9px;
    transition: width 0.8s ease-in-out;
}

.meter-fill-clickbait {
    background: linear-gradient(90deg, #f87171 0%, #ef4444 100%);
}

.meter-fill-legitimate {
    background: linear-gradient(90deg, #34d399 0%, #10b981 100%);
}

.meter-text {
    position: absolute;
    right: 12px;
    top: 50%;
    transform: translateY(-50%);
    font-size: 13px;
    font-weight: 600;
    color: #ffffff;
}

/* Output detail tags */
.details-section-title {
    font-size: 16px;
    font-weight: 600;
    margin: 15px 0 10px 0;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.badge-container {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
    gap: 12px;
    margin-top: 10px;
}

.fact-badge {
    background: rgba(15, 23, 42, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 12px;
    padding: 12px;
    font-size: 14px;
    font-weight: 500;
    display: flex;
    flex-direction: column;
    gap: 4px;
}

.fact-badge-label {
    font-size: 11px;
    text-transform: uppercase;
    color: #94a3b8;
    letter-spacing: 0.5px;
}

.fact-badge-value {
    font-size: 15px;
    font-weight: 600;
    color: #f1f5f9;
}

.fact-badge.highlighted {
    border-color: rgba(239, 68, 68, 0.4);
    background: rgba(239, 68, 68, 0.06);
}
.fact-badge.highlighted .fact-badge-value {
    color: #fca5a5;
}

.fact-badge.good {
    border-color: rgba(16, 185, 129, 0.4);
    background: rgba(16, 185, 129, 0.06);
}
.fact-badge.good .fact-badge-value {
    color: #a7f3d0;
}

/* Custom styled inputs and buttons */
div.stTextInput > div > div > input {
    background-color: rgba(15, 23, 42, 0.6) !important;
    color: white !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 12px !important;
    padding: 12px 18px !important;
    font-size: 16px !important;
    transition: all 0.3s ease !important;
}
div.stTextInput > div > div > input:focus {
    border-color: #818cf8 !important;
    box-shadow: 0 0 15px rgba(129, 140, 248, 0.4) !important;
}

/* Button styling */
div.stButton > button {
    background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 12px 28px !important;
    font-weight: 600 !important;
    font-size: 16px !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 15px rgba(99, 102, 241, 0.3) !important;
    width: 100% !important;
}
div.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 25px rgba(99, 102, 241, 0.5) !important;
    background: linear-gradient(135deg, #818cf8 0%, #6366f1 100%) !important;
}
div.stButton > button:active {
    transform: translateY(0) !important;
}

/* Video info card */
.video-card {
    background: rgba(15, 23, 42, 0.3);
    border: 1px solid rgba(255, 255, 255, 0.05);
    border-radius: 16px;
    overflow: hidden;
    padding: 20px;
}

.video-title-container {
    margin-top: 15px;
}

.video-title-label {
    font-size: 12px;
    font-weight: 600;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-bottom: 4px;
}

.video-title-val {
    font-size: 18px;
    font-weight: 600;
    color: #ffffff;
    line-height: 1.4;
}

.thumbnail-wrapper {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.4);
}

/* Manual checkbox color */
.stCheckbox > label > span {
    color: #cbd5e1 !important;
}
</style>
""", unsafe_allow_html=True)

# Load classifier model
try:
    model = load_clickbait_model()
    model_loaded = True
except Exception as e:
    model_loaded = False
    model_error = str(e)

# Header layout
st.markdown('<div class="main-title">YouTube Clickbait Classifier</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Enter a video link to evaluate content metrics and classify credibility.</div>', unsafe_allow_html=True)

if not model_loaded:
    st.error(f"Model file could not be loaded: {model_error}")
    st.stop()

# Helper function to extract YouTube metadata using oEmbed
def fetch_youtube_metadata(youtube_url):
    oembed_url = f"https://www.youtube.com/oembed?url={youtube_url}&format=json"
    try:
        r = requests.get(oembed_url, timeout=10)
        if r.status_code == 200:
            return r.json()
    except Exception:
        pass
    return None

# App main structure
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    # Form input
    url_input = st.text_input("YouTube Video URL", placeholder="https://www.youtube.com/watch?v=...")
    
    # Manual title option
    manual_mode = st.checkbox("Or input a title manually")
    manual_title = ""
    if manual_mode:
        manual_title = st.text_input("Enter Title to Analyze", placeholder="You Won't Believe What Happened Next")

    analyze_button = st.button("Analyze Video")
    
    st.markdown('</div>', unsafe_allow_html=True)

# Prediction Logic
if analyze_button:
    title_to_classify = ""
    thumbnail_url = None
    fetched_meta = None

    if manual_mode:
        if not manual_title.strip():
            st.warning("Please enter a title to analyze.")
        else:
            title_to_classify = manual_title.strip()
    else:
        if not url_input.strip():
            st.warning("Please enter a YouTube Video URL.")
        else:
            # Show a loading spinner
            with st.spinner("Fetching video details from YouTube..."):
                fetched_meta = fetch_youtube_metadata(url_input.strip())
                
            if fetched_meta:
                title_to_classify = fetched_meta.get("title", "")
                thumbnail_url = fetched_meta.get("thumbnail_url", "")
            else:
                st.error("Could not fetch metadata for this YouTube link. Please ensure it is a valid, public video, or check the Manual Title option.")

    if title_to_classify:
        # Run classifier
        try:
            # Model prediction
            prediction = model.predict([title_to_classify])[0]
            probability = model.predict_proba([title_to_classify])[0][1] # clickbait probability
            
            # Setup columns for side-by-side visualization
            col1, col2 = st.columns([1.1, 0.9])
            
            with col1:
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown('<div class="column-title">Video Information</div>', unsafe_allow_html=True)
                
                # Show thumbnail and video title inside a nice visual wrapper
                if thumbnail_url:
                    st.markdown('<div class="thumbnail-wrapper">', unsafe_allow_html=True)
                    st.image(thumbnail_url, width='stretch')
                    st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown(f"""
                <div class="video-title-container">
                    <div class="video-title-label">Title</div>
                    <div class="video-title-val">{title_to_classify}</div>
                </div>
                """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
            with col2:
                st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                st.markdown('<div class="column-title">Analysis Verdict</div>', unsafe_allow_html=True)
                
                # Banners based on prediction (no emojis)
                if prediction == 1:
                    st.markdown(f"""
                    <div class="clickbait-banner">
                        <div class="banner-title">Clickbait Detected</div>
                        <div class="banner-subtitle">This title displays high indicators of clickbait features.</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    fill_class = "meter-fill-clickbait"
                else:
                    st.markdown(f"""
                    <div class="legitimate-banner">
                        <div class="banner-title">Legitimate Title</div>
                        <div class="banner-subtitle">This title matches standard news reporting guidelines.</div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    fill_class = "meter-fill-legitimate"
                
                # Custom designed score meter
                prob_percentage = probability * 100
                st.markdown('<div class="details-section-title">Clickbait Probability</div>', unsafe_allow_html=True)
                st.markdown(f"""
                <div class="meter-container">
                    <div class="meter-fill {fill_class}" style="width: {prob_percentage:.1f}%;"></div>
                    <div class="meter-text">{prob_percentage:.1f}%</div>
                </div>
                """, unsafe_allow_html=True)
                
                # Compute feature breakdown for explanation
                length = len(title_to_classify)
                excl_count = title_to_classify.count('!')
                q_count = title_to_classify.count('?')
                caps_ratio = getCapRatio(title_to_classify)
                starts_num = 1 if title_to_classify.strip() and title_to_classify.strip()[0].isdigit() else 0
                buzz_present = getBuzzWords(title_to_classify)
                
                st.markdown('<div class="details-section-title">Feature breakdown</div>', unsafe_allow_html=True)
                st.markdown('<div class="badge-container">', unsafe_allow_html=True)
                
                # Display metric cards
                # Buzzwords
                if buzz_present == 1:
                    st.markdown("""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Buzzwords</span>
                        <span class="fact-badge-value">Triggered</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="fact-badge good">
                        <span class="fact-badge-label">Buzzwords</span>
                        <span class="fact-badge-value">None found</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Capitalization Ratio
                if caps_ratio > 0.3:
                    st.markdown(f"""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">ALL CAPS Ratio</span>
                        <span class="fact-badge-value">{caps_ratio * 100:.1f}%</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="fact-badge good">
                        <span class="fact-badge-label">ALL CAPS Ratio</span>
                        <span class="fact-badge-value">{caps_ratio * 100:.1f}%</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Exclamation count
                if excl_count > 0:
                    st.markdown(f"""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Exclamation Count</span>
                        <span class="fact-badge-value">{excl_count} found</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="fact-badge good">
                        <span class="fact-badge-label">Exclamations</span>
                        <span class="fact-badge-value">Normal</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Question Marks
                if q_count > 0:
                    st.markdown(f"""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Question Count</span>
                        <span class="fact-badge-value">{q_count} found</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Starts with number
                if starts_num == 1:
                    st.markdown("""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Number Hook</span>
                        <span class="fact-badge-value">Starts with number</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div class="fact-badge good">
                        <span class="fact-badge-label">Number Hook</span>
                        <span class="fact-badge-value">None</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                # Title Length
                if length > 70:
                    st.markdown(f"""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Title Length</span>
                        <span class="fact-badge-value">{length} chars (Long)</span>
                    </div>
                    """, unsafe_allow_html=True)
                elif length < 25:
                    st.markdown(f"""
                    <div class="fact-badge highlighted">
                        <span class="fact-badge-label">Title Length</span>
                        <span class="fact-badge-value">{length} chars (Short)</span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="fact-badge good">
                        <span class="fact-badge-label">Title Length</span>
                        <span class="fact-badge-value">{length} chars (Normal)</span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
            
        except Exception as e:
            st.error(f"Error classifying title: {e}")
