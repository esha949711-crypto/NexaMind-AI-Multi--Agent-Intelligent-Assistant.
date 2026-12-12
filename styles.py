
import streamlit as st


def load_css():

    st.markdown(
        """
        <style>

        /* =====================================
           GLOBAL CONFIGURATION
        ===================================== */

        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap'
        );

        :root {
            --background: #080D1B;
            --surface: #10182B;
            --surface-light: #17223A;
            --primary: #6C8CFF;
            --secondary: #A78BFA;
            --cyan: #53D8F5;
            --text: #F4F7FF;
            --muted: #9AA8C2;
            --border: rgba(148, 163, 184, 0.15);
        }

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 15% 5%,
                    rgba(67, 97, 238, 0.13),
                    transparent 30%
                ),
                radial-gradient(
                    circle at 90% 30%,
                    rgba(139, 92, 246, 0.10),
                    transparent 28%
                ),
                var(--background);

            color: var(--text);
        }

        .main .block-container {
            max-width: 1450px;
            padding-top: 2.3rem;
            padding-bottom: 4rem;
        }

        /* =====================================
           HIDE STREAMLIT ELEMENTS
        ===================================== */

        #MainMenu {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }

        header[data-testid="stHeader"] {
            background: transparent;
        }

        [data-testid="stToolbar"] {
            visibility: hidden;
        }

        /* =====================================
           SIDEBAR
        ===================================== */

        section[data-testid="stSidebar"] {
            background: #0D1425;
            border-right: 1px solid var(--border);
        }

        section[data-testid="stSidebar"] > div {
            padding: 1.5rem 1.2rem;
        }

        section[data-testid="stSidebar"] h3 {
            color: #E8EEFF;
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1rem;
            margin-top: 1rem;
        }

        .brand-mark {
            width: 48px;
            height: 48px;
            border-radius: 15px;

            display: flex;
            align-items: center;
            justify-content: center;

            font-size: 27px;
            font-weight: 700;

            color: white;

            background: linear-gradient(
                135deg,
                #536DFF,
                #A56BFF
            );

            box-shadow:
                0 8px 30px rgba(108, 140, 255, 0.30);
        }

        .brand-name {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.7rem;
            font-weight: 700;
            color: white;
            margin-top: 13px;
            letter-spacing: -1px;
        }

        .brand-name span {
            color: #8C9EFF;
        }

        .brand-caption {
            font-size: 0.62rem;
            letter-spacing: 2px;
            color: #8795B3;
            margin-top: 4px;
            line-height: 1.7;
        }

        .sidebar-note {
            background: linear-gradient(
                135deg,
                rgba(80, 105, 255, 0.15),
                rgba(150, 100, 255, 0.10)
            );

            border: 1px solid rgba(130, 140, 255, 0.20);
            border-radius: 14px;

            padding: 16px;
            margin-top: 25px;

            color: #CFD9F5;
            font-size: 0.82rem;
            line-height: 1.6;
        }

        .sidebar-footer {
            color: #74819E;
            font-size: 0.62rem;
            letter-spacing: 1.2px;
            margin-top: 25px;
            text-align: center;
        }

        /* =====================================
           HERO SECTION
        ===================================== */

        .hero {
            position: relative;
            overflow: hidden;

            background: linear-gradient(
                120deg,
                rgba(23, 37, 75, 0.96),
                rgba(31, 27, 72, 0.95),
                rgba(15, 40, 65, 0.95)
            );

            border: 1px solid rgba(130, 150, 255, 0.22);
            border-radius: 24px;

            padding: 48px 45px;
            margin-bottom: 35px;

            box-shadow:
                0 18px 60px rgba(0, 0, 0, 0.22);
        }

        .hero::after {
            content: "";
            position: absolute;

            width: 320px;
            height: 320px;

            right: -80px;
            top: -130px;

            background: radial-gradient(
                circle,
                rgba(113, 124, 255, 0.30),
                transparent 70%
            );

            pointer-events: none;
        }

        .eyebrow {
            color: #A9B8FF;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 2.5px;
            margin-bottom: 20px;
        }

        .hero h1 {
            font-family: 'Space Grotesk', sans-serif;

            color: white;
            font-size: clamp(2.5rem, 5vw, 4rem);

            font-weight: 700;
            letter-spacing: -2.5px;
            line-height: 1.12;

            margin: 0;
        }

        .hero h1 span {
            background: linear-gradient(
                90deg,
                #8CA7FF,
                #C2A0FF,
                #6CE1FF
            );

            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero p {
            max-width: 650px;
            color: #BCC8E2;
            font-size: 1rem;
            line-height: 1.8;
            margin-top: 20px;
        }

        .hero-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            margin-top: 25px;
        }

        .hero-tags span {
            padding: 9px 14px;
            border-radius: 30px;

            background: rgba(255, 255, 255, 0.07);
            border: 1px solid rgba(255, 255, 255, 0.13);

            color: #DCE5FF;
            font-size: 0.75rem;
        }

        /* =====================================
           SECTION HEADINGS
        ===================================== */

        .section-kicker {
            color: #879EFF;
            font-size: 0.68rem;
            font-weight: 700;
            letter-spacing: 2px;
            margin-bottom: 16px;
        }

        .chat-heading {
            margin-top: 40px;
            margin-bottom: 20px;
        }

        .chat-heading h2 {
            font-family: 'Space Grotesk', sans-serif;
            color: #F5F7FF;
            font-size: 1.65rem;
            font-weight: 600;
            letter-spacing: -0.7px;
        }

        /* =====================================
           AGENT CARDS
        ===================================== */

        .agent-card {
            min-height: 155px;

            padding: 20px 17px;

            border-radius: 17px;

            background: linear-gradient(
                145deg,
                rgba(24, 36, 62, 0.96),
                rgba(17, 25, 44, 0.96)
            );

            border: 1px solid var(--border);

            transition: all 0.25s ease;
        }

        .agent-card:hover {
            transform: translateY(-5px);

            border-color: rgba(126, 148, 255, 0.55);

            box-shadow:
                0 12px 30px rgba(70, 90, 180, 0.13);
        }

        .agent-icon {
            width: 43px;
            height: 43px;

            display: flex;
            align-items: center;
            justify-content: center;

            border-radius: 13px;

            color: #DCE5FF;
            font-size: 24px;

            background: linear-gradient(
                135deg,
                rgba(91, 116, 255, 0.30),
                rgba(165, 110, 255, 0.25)
            );

            margin-bottom: 15px;
        }

        .agent-title {
            color: #F0F3FF;
            font-size: 0.85rem;
            font-weight: 700;
            margin-bottom: 7px;
        }

        .agent-desc {
            color: #91A0BC;
            font-size: 0.72rem;
            line-height: 1.5;
        }

        /* =====================================
           CHAT INTERFACE
        ===================================== */

        [data-testid="stChatMessage"] {
            background: rgba(19, 29, 49, 0.85);

            border: 1px solid var(--border);
            border-radius: 16px;

            padding: 18px;
            margin-bottom: 15px;
        }

        [data-testid="stChatMessage"] p {
            color: #E8EEFF;
            line-height: 1.75;
        }

        .agent-label {
            display: inline-block;

            color: #A9BAFF;
            font-size: 0.72rem;
            font-weight: 700;

            letter-spacing: 0.5px;

            margin-bottom: 10px;
        }

        [data-testid="stChatInput"] {
            border: 1px solid rgba(125, 145, 255, 0.30);
            border-radius: 15px;

            background: #111B30;
        }

        [data-testid="stChatInput"] textarea {
            color: white !important;
        }

        [data-testid="stChatInput"] textarea::placeholder {
            color: #8997B2 !important;
        }

        /* =====================================
           INPUTS AND SELECTBOXES
        ===================================== */

        .stSelectbox label,
        .stSlider label {
            color: #C8D3EC !important;
            font-weight: 600;
        }

        .stSelectbox > div > div {
            background: #17233B;
            border-color: rgba(140, 160, 255, 0.18);
            border-radius: 10px;
        }

        .stSelectbox div,
        .stSelectbox span {
            color: #F1F4FF;
        }

        /* =====================================
           BUTTONS
        ===================================== */

        .stButton > button {
            border: 1px solid rgba(130, 150, 255, 0.35);

            border-radius: 11px;

            background: linear-gradient(
                100deg,
                #536FFF,
                #805DDE
            );

            color: white;

            font-weight: 600;
            padding: 10px 15px;

            transition: all 0.25s ease;
        }

        .stButton > button:hover {
            border-color: #AAB9FF;

            box-shadow:
                0 8px 24px rgba(105, 115, 255, 0.25);

            transform: translateY(-2px);
            color: white;
        }

        /* =====================================
           ALERTS
        ===================================== */

        [data-testid="stAlert"] {
            border-radius: 12px;
        }

        /* =====================================
           DIVIDERS
        ===================================== */

        hr {
            border-color: rgba(148, 163, 184, 0.13);
        }

        /* =====================================
           FOOTER
        ===================================== */

        .bottom-caption {
            text-align: center;

            color: #687794;

            font-size: 0.66rem;
            letter-spacing: 1.7px;

            margin-top: 55px;
            padding-top: 22px;

            border-top: 1px solid var(--border);
        }

        /* =====================================
           RESPONSIVE DESIGN
        ===================================== */

        @media (max-width: 768px) {

            .main .block-container {
                padding: 1rem;
            }

            .hero {
                padding: 30px 23px;
            }

            .hero h1 {
                font-size: 2.4rem;
            }

            .hero p {
                font-size: 0.9rem;
            }

            .agent-card {
                margin-bottom: 10px;
            }

            .chat-heading h2 {
                font-size: 1.35rem;
            }

        }

        /* NexaMind v2 polish */
        .agent-card {
            height: 100%;
            min-height: 168px;
            display: flex;
            flex-direction: column;
            justify-content: flex-start;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
        }

        .agent-title {
            line-height: 1.35;
            min-height: 2.3em;
        }

        [data-testid="stChatMessage"] pre {
            border: 1px solid rgba(140, 160, 255, 0.22);
            border-radius: 12px;
            background: #0A1222;
        }

        [data-testid="stChatMessage"] code {
            color: #C9D5FF;
        }

        [data-testid="stAlert"] p {
            color: inherit;
            line-height: 1.6;
        }

        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
            color: #AAB8D2;
        }

        @media (max-width: 900px) {
            .hero { padding: 34px 28px; }
            .hero h1 { letter-spacing: -1.5px; }
        }

        @media (max-width: 520px) {
            .hero { padding: 26px 20px; border-radius: 18px; }
            .hero h1 { font-size: 2.15rem; }
            .hero-tags { gap: 7px; }
            .hero-tags span { font-size: 0.68rem; }
            .agent-card { min-height: 145px; padding: 15px 13px; }
        }

        </style>
        """,
        unsafe_allow_html=True
    )
