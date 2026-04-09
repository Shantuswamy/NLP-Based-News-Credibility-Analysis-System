import streamlit as st
import requests
import joblib

st.set_page_config(
    page_title="Veritas Lens",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

api_url="http://127.0.0.1:8000"

def load_styles() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;700&family=DM+Serif+Display:ital@0;1&display=swap');

        :root {
            --bg: #f5efe6;
            --paper: rgba(255, 251, 245, 0.88);
            --paper-strong: rgba(255, 248, 240, 0.98);
            --ink: #1e1b18;
            --muted: #6e6359;
            --accent: #d96c3f;
            --accent-deep: #9c3d1d;
            --teal: #1f6d66;
            --gold: #caa768;
            --line: rgba(30, 27, 24, 0.09);
            --shadow: 0 20px 60px rgba(62, 33, 16, 0.12);
        }

        .stApp {
            background:
                radial-gradient(circle at top left, rgba(217, 108, 63, 0.18), transparent 30%),
                radial-gradient(circle at top right, rgba(31, 109, 102, 0.16), transparent 28%),
                linear-gradient(135deg, #f8f1e7 0%, #efe4d3 45%, #f3ebde 100%);
            color: var(--ink);
            font-family: 'Space Grotesk', sans-serif;
        }

        .block-container {
            padding-top: 2rem;
            padding-bottom: 2.5rem;
            max-width: 1200px;
            colors:#9ED3DC;
        }

        h1, h2, h3 {
            color: var(--ink);
            letter-spacing: -0.03em;
        }

        .hero-shell {
            position: relative;
            overflow: hidden;
            border-radius: 32px;
            background: linear-gradient(140deg, rgba(255, 250, 244, 0.96), rgba(248, 237, 224, 0.9));
            border: 1px solid rgba(255, 255, 255, 0.65);
            box-shadow: var(--shadow);
            padding: 2.5rem;
            margin-bottom: 1.5rem;
        }

        .hero-shell::before,
        .hero-shell::after {
            content: "";
            position: absolute;
            border-radius: 999px;
            filter: blur(8px);
        }

        .hero-shell::before {
            width: 220px;
            height: 220px;
            background: rgba(217, 108, 63, 0.14);
            top: -70px;
            right: -40px;
        }

        .hero-shell::after {
            width: 180px;
            height: 180px;
            background: rgba(31, 109, 102, 0.14);
            bottom: -70px;
            left: -30px;
        }

        .eyebrow {
            display: inline-block;
            padding: 0.35rem 0.7rem;
            border-radius: 999px;
            background: rgba(31, 109, 102, 0.09);
            color: var(--teal);
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            margin-bottom: 0.8rem;
        }

        .hero-title {
            font-family: 'DM Serif Display', serif;
            font-size: clamp(2.6rem, 4vw, 4.8rem);
            line-height: 0.95;
            margin: 0;
            max-width: 8ch;
        }

        .hero-copy {
            font-size: 1.02rem;
            line-height: 1.7;
            color: var(--muted);
            max-width: 56ch;
            margin-top: 1rem;
        }

        .glass-card {
            background: var(--paper);
            border: 1px solid rgba(255, 255, 255, 0.78);
            border-radius: 24px;
            box-shadow: var(--shadow);
            padding: 1.4rem;
            height: 100%;
            backdrop-filter: blur(12px);
        }

        .metric-card {
            border-radius: 24px;
            padding: 1.2rem 1.25rem;
            background: linear-gradient(180deg, rgba(255,255,255,0.78), rgba(255,248,240,0.98));
            border: 1px solid rgba(30, 27, 24, 0.06);
            min-height: 132px;
        }

        .metric-label {
            color: var(--muted);
            font-size: 0.86rem;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-bottom: 0.6rem;
        }

        .metric-value {
            font-size: 2rem;
            font-weight: 700;
            line-height: 1;
            margin-bottom: 0.5rem;
        }

        .metric-detail {
            color: var(--muted);
            font-size: 0.95rem;
            line-height: 1.55;
        }

        .section-title {
            font-family: 'DM Serif Display', serif;
            font-size: 2rem;
            margin-top: 0.5rem;
            margin-bottom: 0.75rem;
        }

        .section-copy {
            color: var(--muted);
            margin-bottom: 1rem;
            line-height: 1.7;
        }

        .nav-wrap {
            display: flex;
            gap: 0.7rem;
            flex-wrap: wrap;
            margin: 0.6rem 0 1.3rem 0;
        }

        .nav-chip {
            padding: 0.55rem 0.95rem;
            border-radius: 999px;
            border: 1px solid var(--line);
            background: rgba(255,255,255,0.55);
            font-size: 0.9rem;
            color: var(--muted);
        }

        .article-card {
            background: linear-gradient(180deg, rgba(255,255,255,0.85), rgba(249,241,232,0.95));
            border: 1px solid rgba(30, 27, 24, 0.08);
            border-radius: 22px;
            padding: 1.15rem;
            margin-bottom: 1rem;
            min-height: 220px;
            box-shadow: 0 14px 30px rgba(62, 33, 16, 0.08);
        }

        .article-source {
            color: var(--accent-deep);
            font-size: 0.8rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
        }

        .article-title {
            font-size: 1.18rem;
            font-weight: 700;
            margin: 0.55rem 0 0.6rem 0;
            color: var(--ink);
        }

        .article-summary {
            color: var(--muted);
            line-height: 1.65;
            font-size: 0.96rem;
            margin-bottom: 0.85rem;
        }

        .tag-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem;
            margin-top: 0.8rem;
        }

        .tag {
            padding: 0.28rem 0.6rem;
            border-radius: 999px;
            background: rgba(31, 109, 102, 0.09);
            color: var(--teal);
            font-size: 0.8rem;
            font-weight: 600;
        }

        .verdict-true {
            border-left: 5px solid var(--teal);
        }

        .verdict-fake {
            border-left: 5px solid var(--accent);
        }

        .train-card {
            background: var(--paper-strong);
            border: 1px solid rgba(30, 27, 24, 0.08);
            border-radius: 20px;
            padding: 1rem 1.1rem;
            margin-bottom: 0.85rem;
        }

        .result-shell {
            border-radius: 28px;
            padding: 1.45rem;
            background: linear-gradient(140deg, rgba(255,255,255,0.85), rgba(248,241,232,0.98));
            box-shadow: var(--shadow);
            border: 1px solid rgba(255,255,255,0.78);
        }

        .result-banner {
            display: inline-block;
            padding: 0.5rem 0.85rem;
            border-radius: 999px;
            font-weight: 700;
            margin-bottom: 1rem;
        }

        .true-banner {
            background: rgba(31, 109, 102, 0.11);
            color: var(--teal);
        }

        .fake-banner {
            background: rgba(217, 108, 63, 0.13);
            color: var(--accent-deep);
        }

        .login-panel {
            background: linear-gradient(160deg, rgba(255,250,245,0.94), rgba(247,233,220,0.92));
            border-radius: 28px;
            padding: 1.7rem;
            box-shadow: var(--shadow);
            border: 1px solid rgba(255,255,255,0.7);
        }

        .stButton > button {
            border-radius: 999px;
            border: none;
            padding: 0.8rem 1.3rem;
            background: linear-gradient(135deg, #d96c3f, #b34e28);
            color: white;
            font-weight: 700;
            letter-spacing: 0.02em;
            box-shadow: 0 10px 25px rgba(179, 78, 40, 0.28);
        }

        .stTextInput > div > div > input,
        .stTextArea textarea,
        .stSelectbox [data-baseweb="select"] {
            border-radius: 18px !important;
            background: rgba(255, 255, 255, 0.76) !important;
            border: 1px solid rgba(30, 27, 24, 0.08) !important;
        }

        div[data-testid="stHorizontalBlock"] > div:has(.floating-note) {
            align-self: stretch;
        }

        .floating-note {
            border-radius: 24px;
            padding: 1.1rem;
            background: linear-gradient(135deg, rgba(31,109,102,0.92), rgba(16,77,73,0.88));
            color: #f4efe8;
            min-height: 100%;
        }

        .floating-note h4 {
            color: #fff8f2;
            margin-bottom: 0.7rem;
        }

        .divider {
            height: 1px;
            width: 100%;
            background: linear-gradient(90deg, transparent, rgba(30,27,24,0.14), transparent);
            margin: 1rem 0 1.4rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )



def initialize_state() -> None:
    if "page" not in st.session_state:
        st.session_state.page = "Login"
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "prediction_result" not in st.session_state:
        st.session_state.prediction_result = None


def set_page(page_name: str) -> None:
    st.session_state.page = page_name


def top_nav() -> None:
    
    col1, col2, col3, col4 = st.columns([1, 1, 1, 1.2])
    with col1:
        if st.button("Login", use_container_width=True):
            set_page("Login")
    with col2:
        if st.session_state.logged_in:
            if st.button("Prediction", use_container_width=True):
                set_page("Prediction")
    with col3:
        if st.session_state.logged_in:
            if st.button("Recommendations", use_container_width=True):
                set_page("Recommendations")
    with col4:
        if st.session_state.logged_in:
            if st.button("Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.page = "Login"


def render_shell(title: str, copy: str) -> None:
    st.markdown(
        f"""
        <div class="hero-shell">
            <div class="eyebrow">Veritas Lens Interface</div>
            <h1 class="hero-title">{title}</h1>
            <p class="hero-copy">{copy}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_login_page() -> None:
    render_shell(
        "Read with clarity, not chaos.",
        "A front-end experience for spotting suspicious claims, surfacing reliable reporting, and guiding readers toward better information habits.",
    )
    left, right = st.columns([1.2, 0.8], gap="large")
    with left:
        st.markdown(
            """
            <div class="glass-card">
                <div class="section-title">Why this interface feels different</div>
                <div class="section-copy">
                    This dashboard is designed like a digital editorial desk instead of a generic admin panel.
                    It balances warmth, clarity, and focus so users feel guided while checking news credibility.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        c1, c2, c3 = st.columns(3)
        with c1:
            st.markdown(
                """
                <div class="metric-card">
                    <div class="metric-label">Signal</div>
                    <div class="metric-value">93%</div>
                    <div class="metric-detail">Confidence-focused analysis area ready for your prediction endpoint.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                """
                <div class="metric-card">
                    <div class="metric-label">Sources</div>
                    <div class="metric-value">24+</div>
                    <div class="metric-detail">Recommendation page can highlight reliable articles from multiple publishers.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with c3:
            st.markdown(
                """
                <div class="metric-card">
                    <div class="metric-label">Dataset</div>
                    <div class="metric-value">2 Views</div>
                    <div class="metric-detail">Separate space for recommended reads and model training examples.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.markdown(
            """
            <div class="floating-note">
                <h4>Backend hookup notes</h4>
                <p>Keep your FastAPI auth route here later. Right now the login uses local session state so the UI flow works immediately.</p>
                <p>When you are ready, replace the temporary success block with your token or session creation call.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with right:
        st.markdown('<div class="login-panel">Member Login</div>', unsafe_allow_html=True)
    
        
        username = st.text_input("Username or email", placeholder="editor@veritaslens.ai")
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        role = st.selectbox("Workspace role", ["Analyst", "Reader", "Moderator"])
        remember = st.checkbox("Keep me signed in on this device", value=True)
        if st.button("Enter Dashboard", use_container_width=True):
            if username and password:
                st.session_state.logged_in = True
                st.session_state.page = "Prediction"
                st.success(f"Signed in as {username} ({role}). Replace this block with your FastAPI login endpoint later.")
            else:
                st.error("Enter both username and password to continue.")
        st.caption(f"Session mode: {'persistent' if remember else 'temporary'}")
        st.caption("Use this screen as the access point to your fake news detection workspace.")
       


def render_prediction_page() -> None:
    render_shell(
        "Screen headlines before they spread.",
        "Paste article text, a link, or a suspicious claim and route it to your prediction endpoint. The layout below already reserves space for verdict, confidence, and reasoning.",
    )
    
    st.markdown(
            """
            <div class="glass-card">
                <div class="section-title">Prediction Workspace</div>
                
            </div>
            """,
            unsafe_allow_html=True,
    )
        # input_mode = st.selectbox("Analyze by", ["Article Text", "Headline", "URL"])
        
    left, right = st.columns([1.2, 0.8], gap="large")
    with left:# headline = st.text_input("Headline", placeholder="Enter the article headline or suspicious claim")
            article_text = st.text_area(
            "Article content",
            placeholder="Paste the body of the news article here...",
            height=220,
            )

        # calling the post end point
    if st.button("Run Credibility Check", use_container_width=True):
        payload={"text":article_text}
        response=requests.post(f"{api_url}/Predict",json=payload)
        if response.status_code==200:
            st.write("Request Successful")
        else:
            st.error("Failed to get a response from the backend.")

        
        with right:
                st.divider() # Adds a clean line
                st.subheader("Analysis Results")
                col1, col2,col3 = st.columns(3)

                with col1:
                    st.write(response.json()["message"]["prediction"])

                with col2:
                    st.write(response.json()["message"]["confidence"])
                with col3:
                    st.write(response.json()["latency"])

            

            
        
            


def render_recommendation_page() -> None:
    render_shell(
        "Guide readers toward stronger sources.",
        "This recommendation page showcases trustworthy articles worth reading next and a separate training-data section so users understand the editorial character of your model.",
    )
    top_left, top_right = st.columns([1.05, 0.95], gap="large")
    with top_left:
        st.markdown(
            """
            <div class="glass-card">
                <div class="section-title">Recommended True Articles</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with top_right:
        st.markdown(
            """
            <div class="floating-note">
                <h4>Read Articles from world Wide</h4>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.title("News Searcher")

# 1. Create the Form
    with st.form("news_form"):
        st.subheader("Search Parameters")
        
        # Input fields
        topic = st.text_input("Article Topic (Query)", placeholder="e.g. Technology")
        count = st.number_input("Number of Articles (Size)", min_value=1, max_value=50, value=2)
        country_code = st.selectbox("Country Code", options=["au", "at", "fr", "az" ,"af"],index=0 )
        language = st.selectbox("Language", options=["en", "hi", "fr", "es" ,"af"], index=0)

        # Every form needs a submit button
        submitted = st.form_submit_button("Get Recommendations")
        if submitted:
            
            if not topic:
                st.error("Please enter a topic!")
        else:
            # Prepare the data as a dictionary
            params = {
                "query": topic,
                "size": count,
                "country": country_code,
                "lang": language
                }
        
            
        try:
            recmonded_response=requests.post(f'{api_url}/recommend',params=params)
            if recmonded_response.status_code==200:
                results=recmonded_response.json()
                st.success(f"Found {len(results.get('data', []))} articles!")
                articles = results.get("data", [])
        
                if not articles:
                    st.warning("No articles found for this topic.")
                
                for article in articles:
                    # Create a visual block for each article
                    with st.container(border=True): 
                        st.subheader(article.get("Title", "No Title"))
                        
                        # Show author and date in a smaller font
                        col1, col2 = st.columns([1, 1])
                        with col1:
                            st.caption(f"👤 {article.get('Author', 'Unknown')}")
                        with col2:
                            st.caption(f"📅 {article.get('Published On', 'N/A')}")
                        
                        # Show the description
                        st.write(article.get("Description", "No description available."))
                        
                        # The clickable link
                        url = article.get("Article link")
                        if url:
                            st.link_button("Read Full Article", url)
                        
                        # Adds a little space between the blocks
                        st.write("") 

            else:
                st.error(f"Error {recmonded_response.status_code}: {recmonded_response.text}")
        except Exception as e:
            st.error(f"Could not connect to backend: {e}")

    

  


def main() -> None:
    load_styles()
    initialize_state()
    top_nav()
    
    if st.session_state.page == "Login":
            
        render_login_page()
    elif st.session_state.page == "Prediction":
        render_prediction_page()
    else:
        render_recommendation_page()


if __name__ == "__main__":
    main()
