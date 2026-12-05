import streamlit as st
import sqlite3
import os
import sys
import pandas as pd

# =========================================================
# 1. CONFIGURATION
# =========================================================

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from backend.router import AdaptiveRouter

st.set_page_config(
    page_title="NeuroRoute AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. ROUTER AND SESSION STATE
# =========================================================

@st.cache_resource
def load_router():
    return AdaptiveRouter()


router = load_router()

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

if "last_result" not in st.session_state:
    st.session_state.last_result = None

if "last_query" not in st.session_state:
    st.session_state.last_query = ""


# =========================================================
# 3. DESIGN SYSTEM
# =========================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
);

/* GLOBAL */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 50% 15%,
            #142b43 0%,
            #0b1729 45%,
            #070d19 100%
        );

    color: #eaf6ff;
}

.block-container {
    max-width: 1700px;
    padding: 1.8rem 2rem 3rem 2rem;
}


/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0e192b;
    border-right: 1px solid #1c4962;

    min-width: 280px !important;
    max-width: 280px !important;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

section[data-testid="stSidebar"] * {
    color: #eaf6ff;
}


/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] div.stButton {
    width: 100% !important;
    margin-bottom: 11px !important;
}

section[data-testid="stSidebar"] div.stButton > button {

    width: 100% !important;
    min-width: 100% !important;
    max-width: 100% !important;

    height: 54px !important;
    min-height: 54px !important;

    box-sizing: border-box !important;

    display: flex !important;
    align-items: center !important;
    justify-content: center !important;

    padding: 0 10px !important;

    background: #17283e !important;
    color: #eafaff !important;

    border: 1px solid #28536d !important;
    border-radius: 12px !important;

    font-size: 14px !important;
    font-weight: 600 !important;

    white-space: nowrap !important;

    transition: all 0.25s ease !important;
}

section[data-testid="stSidebar"] div.stButton > button:hover {

    background: #087e9b !important;
    color: #ffffff !important;

    border-color: #5eeaff !important;

    box-shadow:
        0 0 16px rgba(54, 221, 255, 0.3);

    transform: translateY(-2px);
}

section[data-testid="stSidebar"]
div.stButton > button[kind="primary"] {

    background: linear-gradient(
        90deg,
        #087e9b,
        #13a9c8
    ) !important;

    color: white !important;
    border: 1px solid #65edff !important;

    box-shadow:
        0 0 15px rgba(54, 221, 255, 0.3);
}


/* HEADINGS */

.main-title {
    font-size: 36px;
    font-weight: 800;
    letter-spacing: 1px;
    color: #68eaff;
    margin-bottom: 3px;
}

.subtitle {
    color: #91adc5;
    font-size: 14px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 22px;
    font-weight: 750;
    color: #62eaff;
    margin-bottom: 15px;
}


/* GLASS CARDS */

.glass-card {
    background: linear-gradient(
        145deg,
        rgba(25, 48, 72, 0.85),
        rgba(14, 29, 47, 0.85)
    );

    border: 1px solid rgba(73, 206, 240, 0.22);
    border-radius: 16px;

    padding: 20px;
    margin-bottom: 16px;

    box-shadow:
        0 8px 25px rgba(0, 0, 0, 0.17);
}


/* METRIC CARDS */

.metric-card {

    background: linear-gradient(
        145deg,
        rgba(27, 53, 79, 0.92),
        rgba(16, 36, 58, 0.92)
    );

    border: 1px solid #28617c;
    border-radius: 14px;

    padding: 17px 12px;
    min-height: 112px;

    text-align: center;
}

.metric-label {
    color: #a5c5d9;
    font-size: 12px;
    font-weight: 600;
}

.metric-value {
    color: #62eaff;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}


/* =====================================================
   TRANSPARENT AI ORB
   ===================================================== */

.orb-container {

    display: flex;
    justify-content: center;
    align-items: center;

    height: 320px;

    position: relative;
    overflow: hidden;
}

.orb {

    position: relative;

    width: 220px;
    height: 220px;

    border-radius: 50%;

    /* TRANSPARENT GLASS EFFECT */

    background:
        radial-gradient(
            circle at 35% 25%,
            rgba(190, 250, 255, 0.48) 0%,
            rgba(66, 216, 238, 0.28) 18%,
            rgba(8, 124, 156, 0.19) 45%,
            rgba(16, 36, 64, 0.38) 78%,
            rgba(8, 20, 38, 0.52) 100%
        );

    backdrop-filter: blur(3px);

    border: 2px solid rgba(94, 234, 255, 0.9);

    box-shadow:

        0 0 20px rgba(37, 223, 255, 0.75),

        0 0 55px rgba(37, 223, 255, 0.45),

        0 0 100px rgba(37, 223, 255, 0.2),

        inset 0 0 35px rgba(137, 244, 255, 0.3);

    animation: orbPulse 4s ease-in-out infinite;
}


/* OUTER ROTATING RING */

.orb::before {

    content: "";

    position: absolute;

    width: 270px;
    height: 270px;

    top: -27px;
    left: -27px;

    border-radius: 50%;

    border: 2px solid rgba(83, 229, 255, 0.7);

    border-top-color: transparent;
    border-bottom-color: transparent;

    animation: rotateRing 9s linear infinite;
}


/* INNER LIGHT WAVE */

.orb::after {

    content: "";

    position: absolute;

    width: 190px;
    height: 85px;

    left: 13px;
    top: 65px;

    border-radius: 50%;

    background:
        radial-gradient(
            ellipse,
            rgba(100, 244, 255, 0.65),
            rgba(100, 244, 255, 0.1) 45%,
            transparent 75%
        );

    filter: blur(9px);

    transform: rotate(-12deg);

    animation: waveMotion 4s ease-in-out infinite;
}


/* ANIMATIONS */

@keyframes orbPulse {

    0%, 100% {
        transform: scale(1);

        box-shadow:
            0 0 20px rgba(37, 223, 255, 0.65),
            0 0 60px rgba(37, 223, 255, 0.35),
            inset 0 0 35px rgba(137, 244, 255, 0.3);
    }

    50% {
        transform: scale(1.045);

        box-shadow:
            0 0 35px rgba(37, 223, 255, 0.9),
            0 0 85px rgba(37, 223, 255, 0.55),
            inset 0 0 50px rgba(137, 244, 255, 0.5);
    }
}

@keyframes rotateRing {

    from {
        transform: rotate(0deg);
    }

    to {
        transform: rotate(360deg);
    }
}

@keyframes waveMotion {

    0%, 100% {
        transform: translateX(-10px) rotate(-12deg);
        opacity: 0.45;
    }

    50% {
        transform: translateX(12px) rotate(12deg);
        opacity: 1;
    }
}

.orb.processing {
    animation: processingPulse 0.8s ease-in-out infinite;
}

@keyframes processingPulse {

    0%, 100% {
        transform: scale(1);
        filter: brightness(1);
    }

    50% {
        transform: scale(1.12);
        filter: brightness(1.7);
    }
}

.orb-label {

    text-align: center;

    color: #62eaff;

    font-size: 13px;
    font-weight: 800;

    letter-spacing: 2px;

    margin-bottom: 20px;
}


/* INPUT FIELDS */

.stTextArea textarea {

    background: #14283f !important;
    color: #ffffff !important;

    border: 1px solid #286b87 !important;
    border-radius: 12px !important;

    font-size: 14px !important;
}

.stTextArea textarea:focus {

    border-color: #5eeaff !important;

    box-shadow:
        0 0 10px rgba(94, 234, 255, 0.2);
}

.stSelectbox div[data-baseweb="select"] > div {

    background: #14283f !important;
    color: white !important;

    border-color: #286b87 !important;
    border-radius: 10px !important;
}


/* MAIN BUTTONS */

div.stButton > button {

    background: linear-gradient(
        90deg,
        #087e9b,
        #18b8d7
    ) !important;

    color: #ffffff !important;

    border: 1px solid #5eeaff !important;
    border-radius: 11px !important;

    font-weight: 700 !important;

    min-height: 45px;

    transition: all 0.2s ease;
}

div.stButton > button:hover {

    background: #42dff5 !important;
    color: #071321 !important;

    box-shadow:
        0 0 15px rgba(65, 220, 255, 0.3);
}


/* TABS */

.stTabs [data-baseweb="tab"] {
    color: #b5d4e5;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #5eeaff !important;
}


/* TABLES */

.stDataFrame {
    border: 1px solid #28516a;
    border-radius: 12px;
}


/* RESPONSIVE */

@media (max-width: 900px) {

    .main-title {
        font-size: 27px;
    }

    .orb-container {
        height: 260px;
    }

    .orb {
        width: 175px;
        height: 175px;
    }

    .block-container {
        padding: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)
# =========================================================
# 4. DATABASE
# =========================================================

def get_history():

    database = router.history_manager.database

    with sqlite3.connect(database) as connection:

        rows = connection.execute("""
            SELECT
                timestamp,
                query,
                provider,
                complexity_score,
                confidence_score,
                execution_time,
                escalation_performed
            FROM execution_history
            ORDER BY id DESC
        """).fetchall()

    columns = [
        "Timestamp",
        "Query",
        "Provider",
        "Complexity",
        "Confidence",
        "Execution Time",
        "Escalation"
    ]

    return pd.DataFrame(rows, columns=columns)


# =========================================================
# 5. REUSABLE COMPONENTS
# =========================================================

def metric_card(label, value):

    st.html(f"""
    <div class="metric-card">

        <div class="metric-label">
            {label}
        </div>

        <div class="metric-value">
            {value}
        </div>

    </div>
    """)


def render_orb(processing=False):

    orb_class = "orb processing" if processing else "orb"

    st.html(f"""
    <div class="orb-container">
        <div class="{orb_class}"></div>
    </div>
    """)

    if processing:

        st.html("""
        <div class="orb-label">
            NEUROROUTE PROCESSING
        </div>
        """)

    else:

        st.html("""
        <div class="orb-label">
            NEUROROUTE INTELLIGENCE CORE
        </div>
        """)


def render_topbar():

    st.html("""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        background:linear-gradient(135deg,#14283f,#10243a);
        border:1px solid #28617c;
        border-radius:14px;
        padding:16px 22px;
        margin-bottom:24px;
    ">

        <div style="
            color:#62eaff;
            font-size:20px;
            font-weight:800;
        ">
            🧠 NEUROROUTE AI
        </div>

        <div style="
            color:#53e6c1;
            font-size:13px;
            font-weight:700;
        ">
            ● SYSTEM ONLINE
        </div>

    </div>
    """)


def render_sidebar():

    with st.sidebar:

        st.html("""
        <h1 style="color:#62eaff;font-size:28px;">
            🧠 NeuroRoute
        </h1>

        <p style="
            color:#829db5;
            font-size:11px;
            font-weight:700;
            letter-spacing:1px;
        ">
            ADAPTIVE AI ROUTING PLATFORM
        </p>
        """)

        st.markdown("---")

        st.markdown("### 🧭 Navigation")

        pages = {
            "🏠 Dashboard": "Dashboard",
            "📊 View Analytics": "Analytics",
            "📚 Execution History": "History",
            "⚖️ Compare Providers": "Compare",
            "🧭 Routing Visualization": "Routing"
        }

        for label, page_name in pages.items():

            active = (
                st.session_state.page == page_name
            )

            if st.button(
                label,
                key=f"navigation_{page_name}",
                type="primary" if active else "secondary",
                width="stretch"
            ):

                st.session_state.page = page_name
                st.rerun()

        st.markdown("---")

        st.markdown("### 🔌 Provider Status")

        providers = router.model_manager.available_providers()

        if "Groq" in providers:
            st.success("🟢 Groq Connected")
        else:
            st.error("🔴 Groq Offline")

        if "Gemini" in providers:
            st.success("🟢 Gemini Connected")
        else:
            st.warning("🟡 Gemini Offline")

        st.markdown("---")

        st.caption("DATABASE: SQLITE")
        st.caption("ENGINE: ADAPTIVE ROUTING")


# =========================================================
# 6. RIGHT INFORMATION PANEL
# =========================================================

def render_right_panel():

    st.html("""
    <div class="section-title">
        🔌 System Status
    </div>
    """)

    providers = router.model_manager.available_providers()

    for provider in ["Groq", "Gemini"]:

        if provider in providers:
            st.success(f"● {provider} Online")
        else:
            st.error(f"● {provider} Offline")

    st.markdown("---")

    st.html("""
    <div class="section-title">
        📊 Latest Execution
    </div>
    """)

    # Retrieve the most recent execution from SQLite.
    try:

        history = get_history()

        if not history.empty:

            latest = history.iloc[0]

            metric_card(
                "SELECTED PROVIDER",
                latest["Provider"] or "Unknown"
            )

            metric_card(
                "COMPLEXITY",
                f"{latest['Complexity']}/5"
            )

            metric_card(
                "EXECUTION TIME",
                f"{latest['Execution Time']}s"
            )

        else:

            st.info("No previous execution available.")

    except (sqlite3.Error, KeyError, TypeError) as error:

        st.warning(f"Could not load execution history: {error}")

    st.markdown("---")

    st.html("""
    <div class="section-title">
        ⚡ Capabilities
    </div>
    """)

    capabilities = [
        "Complexity Detection",
        "Adaptive Model Routing",
        "Provider Fallback",
        "Confidence Evaluation",
        "Model Escalation",
        "Execution History"
    ]

    for capability in capabilities:

        st.html(f"""
        <p style="color:#b9d6e8;">
            <span style="color:#5eeaff;">✓</span>
            {capability}
        </p>
        """)


# =========================================================
# 7. SIDEBAR AND TOPBAR
# =========================================================

render_sidebar()

render_topbar()


# =========================================================
# 8. DASHBOARD
# =========================================================

if st.session_state.page == "Dashboard":

    st.html("""
    <div class="main-title">
        Adaptive AI Model Routing
    </div>

    <div class="subtitle">
        Intelligent task analysis, adaptive provider selection
        and response evaluation.
    </div>
    """)

    workspace, information = st.columns(
        [2.15, 1],
        gap="large"
    )

    with workspace:

        st.html("""
        <div class="section-title">
            🧠 AI Intelligence Core
        </div>
        """)

        render_orb()

        st.html("""
        <div class="section-title">
            💬 Ask NeuroRoute
        </div>
        """)

        examples = {
            "Choose an example...": "",
            "Simple Query": "What is artificial intelligence?",
            "Moderate Query": (
                "Explain how machine learning works and describe "
                "its applications."
            ),
            "Complex Query": (
                "Analyze a banking fraud detection system and "
                "recommend an optimized AI architecture considering "
                "scalability, accuracy, security and real-time performance."
            )
        }

        selected_example = st.selectbox(
            "Try an example prompt",
            list(examples.keys())
        )

        query = st.text_area(
            "Enter your question or task",
            value=examples[selected_example],
            height=125,
            placeholder="Ask NeuroRoute anything..."
        )

        generate_button = st.button(
            "🚀 ANALYZE & GENERATE RESPONSE",
            width="stretch"
        )

        if generate_button:

            if not query.strip():

                st.warning("Please enter a query.")

            else:

                processing_placeholder = st.empty()

                with processing_placeholder.container():

                    render_orb(processing=True)

                try:

                    with st.spinner(
                        "Analyzing complexity and selecting provider..."
                    ):

                        result = router.route(query.strip())

                    st.session_state.last_result = result
                    st.session_state.last_query = query.strip()

                except Exception as error:

                    st.error(f"Execution failed: {error}")

                finally:

                    processing_placeholder.empty()

                st.rerun()

        # =================================================
        # AI RESPONSE
        # =================================================

        result = st.session_state.last_result

        if result and result.get("status") == "success":

            st.markdown("---")

            st.html("""
            <div class="section-title">
                🤖 AI Generated Response
            </div>
            """)

            st.markdown(result.get("answer", ""))

            st.download_button(
                "⬇️ Download Response",
                data=result.get("answer", ""),
                file_name="NeuroRoute_Response.txt",
                mime="text/plain"
            )

            st.markdown("---")

            st.html("""
            <div class="section-title">
                📈 Performance Overview
            </div>
            """)

            confidence = result.get("confidence", {})

            c1, c2, c3, c4 = st.columns(4)

            with c1:

                metric_card(
                    "COMPLEXITY",
                    f"{result.get('complexity_score', 0)}/5"
                )

            with c2:

                metric_card(
                    "PROVIDER",
                    result.get("provider", "Unknown")
                )

            with c3:

                metric_card(
                    "CONFIDENCE",
                    f"{confidence.get('confidence_score', 0)}%"
                )

            with c4:

                metric_card(
                    "TIME",
                    f"{result.get('execution_time', 0)}s"
                )

            st.markdown("<br>", unsafe_allow_html=True)

            tab1, tab2, tab3 = st.tabs([
                "🧭 Routing Analysis",
                "📊 Quality Analysis",
                "⚙️ Execution Details"
            ])

            with tab1:

                st.markdown("### Routing Information")

                st.write(
                    "**Recommended Model:**",
                    result.get("recommended_model")
                )

                st.write(
                    "**Selected Provider:**",
                    result.get("provider")
                )

                st.write("**Complexity Reasons:**")

                for reason in result.get("reasons", []):
                    st.write("•", reason)

                if result.get("escalation_performed"):

                    st.success(
                        "Alternative provider response selected."
                    )

                elif result.get("escalation", {}).get("escalate"):

                    st.warning(
                        "Escalation was recommended, but no better "
                        "alternative response was selected."
                    )

                else:

                    st.info("No escalation performed.")

            with tab2:

                score = confidence.get("confidence_score", 0)

                st.markdown("### Confidence Indicator")

                st.progress(
                    min(max(score / 100, 0.0), 1.0)
                )

                st.write(
                    f"Heuristic confidence indicator: {score}%"
                )

                st.caption(
                    "This is a heuristic score, not a verified "
                    "probability that the answer is correct."
                )

                for reason in confidence.get("reasons", []):
                    st.write("•", reason)

            with tab3:

                st.markdown("### Execution Information")

                st.write("**Query:**", result.get("query"))

                st.write("**Provider:**", result.get("provider"))

                st.write(
                    "**Execution Time:**",
                    f"{result.get('execution_time')} seconds"
                )

                st.write(
                    "**Available Providers:**",
                    ", ".join(
                        result.get("available_providers", [])
                    )
                )

    with information:

        render_right_panel()


# =========================================================
# 9. ANALYTICS
# =========================================================

elif st.session_state.page == "Analytics":

    st.html("""
    <div class="main-title">
        Execution Analytics
    </div>

    <div class="subtitle">
        Monitor execution performance and provider usage.
    </div>
    """)

    df = get_history()

    if df.empty:

        st.info("No execution records available yet.")

    else:

        total = len(df)

        groq_count = int(
            (df["Provider"] == "Groq").sum()
        )

        gemini_count = int(
            (df["Provider"] == "Gemini").sum()
        )

        average_time = df["Execution Time"].mean()

        a, b, c, d = st.columns(4)

        with a:
            metric_card("TOTAL EXECUTIONS", total)

        with b:
            metric_card("GROQ EXECUTIONS", groq_count)

        with c:
            metric_card("GEMINI EXECUTIONS", gemini_count)

        with d:
            metric_card(
                "AVERAGE TIME",
                f"{average_time:.2f}s"
            )

        st.markdown("---")

        left, right = st.columns(2)

        with left:

            st.markdown("### Provider Usage")

            provider_data = pd.DataFrame({
                "Executions": [
                    groq_count,
                    gemini_count
                ]
            }, index=["Groq", "Gemini"])

            st.bar_chart(provider_data)

        with right:

            st.markdown("### Complexity Distribution")

            complexity_data = (
                df["Complexity"]
                .value_counts()
                .sort_index()
            )

            st.bar_chart(complexity_data)

        st.markdown("### Execution Time Trend")

        st.line_chart(
            df["Execution Time"].reset_index(drop=True)
        )
        # =========================================================
# 10. EXECUTION HISTORY
# =========================================================

elif st.session_state.page == "History":

    st.html("""
    <div class="main-title">
        Execution History
    </div>

    <div class="subtitle">
        Review previous queries, providers and execution performance.
    </div>
    """)

    df = get_history()

    if df.empty:

        st.info("No execution history found.")

    else:

        st.markdown("### 📚 Previous Executions")

        st.dataframe(
            df,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            "⬇️ Download History CSV",
            data=df.to_csv(index=False),
            file_name="NeuroRoute_History.csv",
            mime="text/csv"
        )

        st.markdown("---")

        st.markdown("### 🗑️ Manage History")

        confirm_clear = st.checkbox(
            "I understand that clearing history cannot be undone."
        )

        if st.button(
            "Clear Execution History",
            disabled=not confirm_clear
        ):

            database = router.history_manager.database

            with sqlite3.connect(database) as connection:

                connection.execute(
                    "DELETE FROM execution_history"
                )

            st.success("Execution history cleared successfully.")

            st.rerun()


# =========================================================
# 11. PROVIDER COMPARISON
# =========================================================

elif st.session_state.page == "Compare":

    st.html("""
    <div class="main-title">
        Provider Comparison
    </div>

    <div class="subtitle">
        Compare Groq and Gemini execution performance.
    </div>
    """)

    df = get_history()

    if df.empty:

        st.info(
            "Run some queries first to generate provider comparison data."
        )

    else:

        groq_data = df[df["Provider"] == "Groq"]
        gemini_data = df[df["Provider"] == "Gemini"]

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### ⚡ Groq")

            if not groq_data.empty:

                st.metric(
                    "Total Executions",
                    len(groq_data)
                )

                st.metric(
                    "Average Execution Time",
                    f"{groq_data['Execution Time'].mean():.3f}s"
                )

                st.metric(
                    "Average Confidence Indicator",
                    f"{groq_data['Confidence'].mean():.1f}%"
                )

            else:

                st.info("No Groq executions recorded.")

        with col2:

            st.markdown("### ✨ Gemini")

            if not gemini_data.empty:

                st.metric(
                    "Total Executions",
                    len(gemini_data)
                )

                st.metric(
                    "Average Execution Time",
                    f"{gemini_data['Execution Time'].mean():.3f}s"
                )

                st.metric(
                    "Average Confidence Indicator",
                    f"{gemini_data['Confidence'].mean():.1f}%"
                )

            else:

                st.info("No Gemini executions recorded.")

        st.markdown("---")

        st.markdown("### 📊 Average Execution Time Comparison")

        comparison = pd.DataFrame({
            "Average Execution Time": {
                "Groq": (
                    groq_data["Execution Time"].mean()
                    if not groq_data.empty else 0
                ),
                "Gemini": (
                    gemini_data["Execution Time"].mean()
                    if not gemini_data.empty else 0
                )
            }
        })

        st.bar_chart(comparison)

        st.caption(
            "Performance depends on query complexity, network conditions, "
            "provider availability and API response time. "
            "Historical results do not guarantee future performance."
        )


# =========================================================
# 12. ROUTING ARCHITECTURE
# =========================================================

elif st.session_state.page == "Routing":

    st.html("""
    <div class="main-title">
        NeuroRoute Architecture
    </div>

    <div class="subtitle">
        Understand how queries travel through the adaptive routing pipeline.
    </div>
    """)

    stages = [
        {
            "number": "01",
            "title": "Query Input",
            "description": (
                "User submits a query to the NeuroRoute platform."
            ),
            "icon": "💬"
        },
        {
            "number": "02",
            "title": "Complexity Analysis",
            "description": (
                "The Complexity Estimator analyzes query length, "
                "keywords and requirements."
            ),
            "icon": "🧠"
        },
        {
            "number": "03",
            "title": "Adaptive Routing",
            "description": (
                "The Model Manager selects a preferred available "
                "provider based on the complexity score."
            ),
            "icon": "🧭"
        },
        {
            "number": "04",
            "title": "AI Execution",
            "description": (
                "The Execution Engine sends the query to the selected "
                "AI provider and measures response time."
            ),
            "icon": "⚡"
        },
        {
            "number": "05",
            "title": "Confidence Evaluation",
            "description": (
                "The Confidence Scorer evaluates response signals "
                "using a heuristic scoring method."
            ),
            "icon": "📊"
        },
        {
            "number": "06",
            "title": "Escalation Engine",
            "description": (
                "If escalation is recommended, another available "
                "provider can be evaluated."
            ),
            "icon": "🔄"
        },
        {
            "number": "07",
            "title": "Final Response",
            "description": (
                "The selected response is returned to the user "
                "and execution information is stored."
            ),
            "icon": "✅"
        }
    ]

    for index, stage in enumerate(stages):

        st.html(f"""
        <div style="
            background:linear-gradient(
                145deg,
                rgba(25,48,72,0.95),
                rgba(14,29,47,0.95)
            );
            border:1px solid rgba(73,206,240,0.35);
            border-radius:15px;
            padding:20px;
            margin-bottom:8px;
            display:flex;
            align-items:center;
            gap:20px;
        ">

            <div style="
                font-size:30px;
                min-width:50px;
                text-align:center;
            ">
                {stage['icon']}
            </div>

            <div style="flex:1;">

                <div style="
                    color:#62eaff;
                    font-size:11px;
                    font-weight:800;
                    letter-spacing:2px;
                ">
                    STAGE {stage['number']}
                </div>

                <div style="
                    color:#ffffff;
                    font-size:19px;
                    font-weight:800;
                    margin:5px 0;
                ">
                    {stage['title']}
                </div>

                <div style="
                    color:#a5c5d9;
                    font-size:13px;
                    line-height:1.6;
                ">
                    {stage['description']}
                </div>

            </div>

        </div>
        """)

        if index < len(stages) - 1:

            st.html("""
            <div style="
                text-align:center;
                color:#62eaff;
                font-size:25px;
                font-weight:800;
                height:35px;
            ">
                ↓
            </div>
            """)

    st.markdown("---")

    st.html("""
    <div class="glass-card">

        <h3 style="color:#62eaff;">
            🔌 Supported AI Providers
        </h3>

        <p style="color:#d4e9f5;">
            <b>Groq:</b> Preferred provider for lower-complexity queries.
        </p>

        <p style="color:#d4e9f5;">
            <b>Gemini:</b> Preferred provider for higher-complexity queries.
        </p>

        <p style="color:#91adc5;font-size:13px;">
            NeuroRoute can attempt another available provider
            when the preferred provider fails or escalation is triggered.
        </p>

    </div>
    """)


# =========================================================
# 13. FOOTER
# =========================================================

st.markdown("---")

st.html("""
<div style="
    text-align:center;
    padding:20px;
    color:#7898b2;
    font-size:12px;
">

    <div style="
        color:#62eaff;
        font-size:15px;
        font-weight:800;
        margin-bottom:8px;
    ">
        🧠 NEUROROUTE AI
    </div>

    Adaptive AI Model Routing System

    <br><br>

    Intelligent Routing | Provider Fallback |
    Confidence Evaluation | Model Escalation

    <br><br>

    Built with Python and Streamlit

</div>
""")