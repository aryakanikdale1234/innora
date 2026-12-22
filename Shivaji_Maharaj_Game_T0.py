import ast

code = r'''import streamlit as st
import base64
import html
import os
import time

# Configure the page
st.set_page_config(page_title="Legend of Shivaji Maharaj", page_icon="🗡️", layout="wide")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def asset_path(filename):
    return os.path.join(BASE_DIR, filename)


@st.cache_data
def _read_bytes_cached(filepath, mtime):
    with open(filepath, "rb") as f:
        return f.read()


def load_asset_bytes(filename):
    full_path = asset_path(filename)
    if os.path.exists(full_path):
        return _read_bytes_cached(full_path, os.path.getmtime(full_path))
    return None


@st.cache_data
def _encode_base64_cached(filepath, mtime):
    with open(filepath, "rb") as f:
        return base64.b64encode(f.read()).decode()


def get_asset_base64(filename):
    full_path = asset_path(filename)
    if os.path.exists(full_path):
        return _encode_base64_cached(full_path, os.path.getmtime(full_path))
    return None


# --- BACKGROUND IMAGE & RESPONSIVE CSS FUNCTION ---
def set_background(image_file):
    encoded_string = get_asset_base64(image_file)
    shared_css = """
            .block-container {
                background-color: rgba(255, 255, 255, 0.90);
                padding: 1.5rem;
                border-radius: 15px;
                box-shadow: 0px 0px 20px rgba(0,0,0,0.8);
                margin-top: 1rem;
                max-width: 95%;
            }
            .main-title {
                font-size: 36px;
                color: #ff6600;
                font-weight: 900;
                text-align: center;
                margin-bottom: 20px;
                text-shadow: 1px 1px 3px rgba(0,0,0,0.2);
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
            }
            .intro-title {
                font-size: 50px;
            }
            .intro-subtitle {
                font-size: 22px;
                text-align: center;
                margin-bottom: 30px;
                font-weight: bold;
                color: #333;
            }
            .intro-highlight {
                color: #ff6600;
                font-size: 28px;
            }
            .credit-text {
                margin-top: 40px;
                text-align: left;
                font-size: 24px;
                font-weight: 900;
                color: #333;
                font-style: italic;
            }
            .app-footer {
                margin-top: 32px;
                padding-top: 12px;
                border-top: 1.5px dashed #ff9933;
                text-align: center;
                font-size: 16px;
                font-weight: 800;
                color: #444;
                font-style: italic;
            }
            .level-title {
                font-size: 28px;
                color: #ff6600;
                font-weight: bold;
                text-align: left;
                margin-left: -1rem;
                margin-bottom: 15px;
            }
            .level-card {
                box-sizing: border-box;
                padding: 14px 12px;
                border-radius: 15px;
                text-align: center;
                box-shadow: 3px 4px 10px rgba(0,0,0,0.15);
                margin-bottom: 10px;
                min-height: 175px;
                height: auto;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                gap: 6px;
                overflow: hidden;
            }
            .level-card-icon {
                font-size: 40px;
                line-height: 1;
                margin: 0;
            }
            .level-card-title {
                margin: 2px 0 0 0;
                padding: 0;
                font-weight: 800;
                font-size: 18px;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
                line-height: 1.25;
            }
            .level-card-subtitle {
                color: #222;
                margin: 2px 0 0 0;
                font-size: 15px;
                font-weight: 800;
                line-height: 1.3;
                background-color: rgba(255,255,255,0.68);
                padding: 4px 12px;
                border-radius: 10px;
                display: inline-block;
                max-width: 100%;
                box-sizing: border-box;
            }
            .secrets-heading {
                color: #ff6600;
                text-align: center;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
                font-weight: bold;
                font-size: 24px;
                margin: 0 0 16px 0;
            }
            .fun-fact-card {
                padding: 60px;
                border-radius: 20px;
                box-shadow: 0px 10px 30px rgba(0,0,0,0.5);
                margin-top: 15px;
            }
            .fun-fact-title {
                font-family: 'Georgia', serif;
                font-size: 44px;
                text-align: center;
                margin-bottom: 8px;
                font-weight: 900;
                line-height: 1.2;
            }
            .fun-fact-subtitle {
                font-family: 'Arial', sans-serif;
                font-style: italic;
                text-align: center;
                margin-bottom: 36px;
                font-size: 28px;
                font-weight: 700;
                line-height: 1.3;
            }
            .fun-fact-body {
                font-size: 26px;
                font-weight: bold;
                line-height: 1.8;
                color: #333;
                font-family: 'Georgia', serif;
                padding: 0 20px;
            }
            .fun-fact-dropcap {
                font-size: 65px;
                float: left;
                line-height: 0.8;
                margin-right: 15px;
                font-weight: 900;
            }
            .fun-fact-highlight {
                font-size: 28px;
            }
            .fun-fact-quote-box {
                padding: 25px;
                margin-top: 30px;
                border-radius: 5px;
            }
            .fun-fact-quote-text {
                text-align: center;
                font-size: 28px;
                margin: 0;
                font-weight: 900;
                font-style: italic;
            }
            div[data-testid="stImage"] img {
                max-width: 100%;
                height: auto;
            }
            div.stButton > button[kind="primary"],
            div.stButton > button[data-testid="stBaseButton-primary"],
            div[data-testid="stFormSubmitButton"] > button {
                background: linear-gradient(180deg, #ff7a1a 0%, #e65200 100%);
                border: 2px solid #cc4400;
                color: #ffffff;
                font-weight: 900;
                font-size: 18px;
                border-radius: 12px;
                box-shadow: 0 4px 0 #993300, 0 6px 12px rgba(0, 0, 0, 0.18), inset 0 1px 0 rgba(255, 255, 255, 0.35);
                transition: transform 0.14s ease, filter 0.14s ease, box-shadow 0.14s ease;
            }
            div.stButton > button[kind="primary"]:hover,
            div.stButton > button[data-testid="stBaseButton-primary"]:hover,
            div[data-testid="stFormSubmitButton"] > button:hover {
                filter: brightness(1.07);
                transform: translateY(-2px);
                color: #ffffff;
            }

            /* --- CREATIVE 3D COLOR-MATCHED ADVENTURE LEVEL BUTTONS --- */
            div[class*="st-key-btn_"] button {
                border-radius: 14px !important;
                padding: 0.55rem 1rem !important;
                color: #ffffff !important;
                letter-spacing: 0.4px !important;
                transition: transform 0.14s ease, filter 0.14s ease, box-shadow 0.14s ease !important;
            }
            div[class*="st-key-btn_"] button p,
            div[class*="st-key-btn_"] button span {
                color: #ffffff !important;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif !important;
                font-weight: 900 !important;
                font-size: 17px !important;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.35) !important;
                letter-spacing: 0.4px !important;
            }
            div[class*="st-key-btn_"] button:hover {
                filter: brightness(1.08) !important;
                transform: translateY(-2px) !important;
            }
            div[class*="st-key-btn_"] button:active {
                transform: translateY(2px) !important;
            }

            /* 1. Family of Bhosales — Royal Amber & Bronze */
            div[class*="st-key-btn_Lineage"] button {
                background: linear-gradient(180deg, #e09114 0%, #8a5200 100%) !important;
                border: 2px solid #6b3f00 !important;
                box-shadow: 0 4px 0 #523000, 0 6px 12px rgba(122, 73, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
            }
            /* 2. Guess the Weapon — Emerald & Forest */
            div[class*="st-key-btn_Weapons"] button {
                background: linear-gradient(180deg, #2eb85c 0%, #007a29 100%) !important;
                border: 2px solid #006622 !important;
                box-shadow: 0 4px 0 #004d1a, 0 6px 12px rgba(0, 153, 51, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
            }
            /* 3. Capture of Torna — Royal Violet & Amethyst */
            div[class*="st-key-btn_Torna"] button {
                background: linear-gradient(180deg, #9933ff 0%, #5900b3 100%) !important;
                border: 2px solid #47008f !important;
                box-shadow: 0 4px 0 #330066, 0 6px 12px rgba(102, 0, 204, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
            }
            /* 4. Birth of a Lion — Sapphire & Royal Blue */
            div[class*="st-key-btn_Early_Years"] button {
                background: linear-gradient(180deg, #2693ff 0%, #0052cc 100%) !important;
                border: 2px solid #0041a3 !important;
                box-shadow: 0 4px 0 #002e73, 0 6px 12px rgba(0, 102, 204, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
            }
            /* 5. Oath of Swarajya — Fiery Crimson & Garnet */
            div[class*="st-key-btn_Oath"] button {
                background: linear-gradient(180deg, #ff4040 0%, #b30000 100%) !important;
                border: 2px solid #8f0000 !important;
                box-shadow: 0 4px 0 #660000, 0 6px 12px rgba(204, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
            }

            /* --- SECRETS OF SWARAJYA GOLDEN PARCHMENT BUTTONS --- */
            div[class*="st-key-ff_"] button {
                background: linear-gradient(180deg, #fff8dc 0%, #ffe49e 100%) !important;
                border: 2.5px solid #d4af37 !important;
                border-radius: 30px !important;
                box-shadow: 0 3px 0 #b8860b, 0 5px 10px rgba(184, 134, 11, 0.22), inset 0 1px 0 rgba(255, 255, 255, 0.8) !important;
                transition: transform 0.14s ease, filter 0.14s ease !important;
            }
            div[class*="st-key-ff_"] button p,
            div[class*="st-key-ff_"] button span {
                color: #7a1f00 !important;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif !important;
                font-weight: 900 !important;
                font-size: 16px !important;
            }
            div[class*="st-key-ff_"] button:hover {
                filter: brightness(1.04) !important;
                transform: translateY(-2px) !important;
            }

            div[data-testid="stForm"] div[data-testid="InputInstructions"] {
                display: none;
            }

            /* Instantly hide stale Level Menu boxes during page switches */
            div[class*="st-key-page_Level_Menu"][data-stale="true"],
            div[class*="st-key-page_Level_Menu"] [data-stale="true"],
            div[data-stale="true"]:has(.level-card),
            div[data-stale="true"]:has(div[class*="st-key-btn_"]),
            div[data-stale="true"]:has(.secrets-heading),
            div[data-stale="true"]:has(div[class*="st-key-ff_"]) {
                display: none !important;
            }

            /* Mobile-only HUD hidden completely on laptops/desktops */
            .mobile-hud,
            div[data-testid="stElementContainer"]:has(.mobile-hud) {
                display: none;
            }

            /* --- MOBILE RESPONSIVE OVERRIDES (PHONES <= 640px) --- */
            @media (max-width: 640px) {
                .stApp {
                    background-attachment: scroll !important;
                }
                .block-container {
                    padding: 0.9rem !important;
                    margin-top: 0.5rem !important;
                    max-width: 98% !important;
                    border-radius: 12px !important;
                }
                .main-title {
                    font-size: 24px !important;
                    margin-bottom: 12px !important;
                }
                .intro-title {
                    font-size: 28px !important;
                }
                .intro-subtitle {
                    font-size: 16px !important;
                    margin-bottom: 18px !important;
                }
                .intro-highlight {
                    font-size: 20px !important;
                }
                .credit-text {
                    margin-top: 20px !important;
                    font-size: 16px !important;
                }
                .app-footer {
                    margin-top: 20px !important;
                    font-size: 13px !important;
                }
                .level-title {
                    font-size: 22px !important;
                    margin-left: 0 !important;
                    margin-bottom: 10px !important;
                }
                .level-card {
                    min-height: 125px !important;
                    padding: 12px 10px !important;
                    gap: 4px !important;
                }
                .level-card-icon {
                    font-size: 32px !important;
                }
                .level-card-title {
                    font-size: 16px !important;
                }
                .level-card-subtitle {
                    font-size: 13px !important;
                    padding: 3px 10px !important;
                }
                div[class*="st-key-btn_"] button p,
                div[class*="st-key-btn_"] button span {
                    font-size: 15px !important;
                }
                .secrets-heading {
                    font-size: 20px !important;
                }
                .fun-fact-card {
                    padding: 18px 14px !important;
                    border-radius: 14px !important;
                }
                .fun-fact-title {
                    font-size: 24px !important;
                }
                .fun-fact-subtitle {
                    font-size: 17px !important;
                    margin-bottom: 18px !important;
                }
                .fun-fact-body {
                    font-size: 16px !important;
                    line-height: 1.65 !important;
                    padding: 0 4px !important;
                }
                .fun-fact-dropcap {
                    font-size: 42px !important;
                    margin-right: 8px !important;
                }
                .fun-fact-highlight {
                    font-size: 17px !important;
                }
                .fun-fact-quote-box {
                    padding: 14px !important;
                    margin-top: 18px !important;
                }
                .fun-fact-quote-text {
                    font-size: 17px !important;
                }
                div[data-testid="stElementContainer"]:has(.mobile-hud) {
                    display: block !important;
                }
                .mobile-hud {
                    display: flex !important;
                    flex-direction: column;
                    gap: 4px;
                    background-color: #ffeedc;
                    border: 2px solid #ff9933;
                    border-radius: 10px;
                    padding: 8px 12px;
                    margin-bottom: 12px;
                    text-align: center;
                }
                .mobile-hud-top {
                    font-size: 15px;
                    font-weight: 900;
                    color: #cc5200;
                }
                .mobile-hud-tip {
                    font-size: 12px;
                    font-weight: 600;
                    color: #444;
                }
            }
    """
    if encoded_string is not None:
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url(data:image/jpeg;base64,{encoded_string});
                background-size: cover;
                background-position: center;
                background-repeat: no-repeat;
                background-attachment: fixed;
                background-color: #000000;
            }}
            {shared_css}
            </style>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"""
            <style>
            .stApp {{ background-color: #000000; }}
            {shared_css}
            </style>
            """,
            unsafe_allow_html=True,
        )
        st.warning(f"Background image '{image_file}' not found in the directory.")


# --- QUESTION BANK ---
questions = {
    "Weapons": [
        {
            "id": "wagh_nakh",
            "image_path": "wagh_nakh.png",
            "answers": ["wagh nakh", "wagh-nakh", "tiger claws", "waghnakh"],
            "label": "Can you identify this iconic weapon used for close-quarters combat?",
        },
        {
            "id": "khanjir",
            "image_path": "khanjir.png",
            "answers": ["khanjir", "khanjar", "dagger", "curved dagger"],
            "label": "What kind of sharp, curved weapon is this?",
        },
        {
            "id": "dandpatta",
            "image_path": "dandpatta.png",
            "answers": ["dandpatta", "danda patta", "patta", "gauntlet sword", "sword", "gauntlet", "guantlet"],
            "label": "Identify this unique long-bladed weapon featuring a gauntlet handle.",
        },
        {
            "id": "bichwa",
            "image_path": "bichwa.png",
            "answers": ["bichwa", "bichhwa", "scorpion's sting", "bichua", "dagger"],
            "label": "This dagger is designed to mimic a certain venomous creature. What is it called?",
        },
        {
            "id": "firangi",
            "image_path": "firangi.png",
            "answers": ["firangi", "phirangi", "straight sword", "sword"],
            "label": "This is a straight, often imported-blade sword. Name it.",
        },
        {
            "id": "katara",
            "image_path": "katara.png",
            "answers": ["katara", "katar", "punch dagger", "kattari", "dagger"],
            "label": "Identify this distinct type of push dagger, known for its H-shaped handle.",
        },
    ],
    "Lineage": [
        {
            "q": "Analyze the royal family tree shown below. Identify the missing members and fill in their correct names in the corresponding fields (press Enter after each name).",
            "type": "fill_in_the_blanks",
            "blanks": [
                {"id": "mother", "label": "1. Labeled 'MOTHER'", "ans": ["jijabai", "jijau", "jijamata", "jija bai", "rajmata jijabai"]},
                {"id": "brother", "label": "2. Labeled 'BROTHER'", "ans": ["sambhaji bhosale", "sambhaji", "sambhaji shahaji", "sambhajiraje", "sambhaji raje"]},
                {
                    "id": "wife3",
                    "label": "3. Labeled 'ANOTHER WIFE'",
                    "ans": [
                        "putalabai", "putala bai", "putalaraje", "kashibai",
                        "saguna bai", "sagunabai", "gunavanta bai", "gunavantabai",
                        "sakvar bai", "sakvarbai",
                    ],
                },
                {"id": "elder_son", "label": "4. Labeled 'ELDER SON'", "ans": ["sambhaji maharaj", "sambhaji", "chhatrapati sambhaji", "sambhajiraje", "sambhaji raje"]},
                {"id": "grandson", "label": "5. Labeled 'SON OF ELDER SON'", "ans": ["shahu maharaj", "shahu", "chhatrapati shahu", "shahuraje", "shahu raje"]},
            ],
        }
    ],
    "Early_Years": [
        {"q": "1. Where was Shivaji Maharaj born?", "options": ["Raigad Fort", "Shivneri Fort", "Pratapgad Fort", "Purandar Fort"], "ans": "Shivneri Fort"},
        {"q": "2. Which local deity was young Shivaji named after?", "options": ["Goddess Tulja Bhavani", "Goddess Mahalakshmi", "Goddess Shivai", "Goddess Ambabai"], "ans": "Goddess Shivai"},
        {"q": "3. In which year was Shivaji Maharaj born?", "options": ["1630", "1627", "1674", "1680"], "ans": "1630"},
        {"q": "4. Who was the early teacher and administrator who mentored young Shivaji in administration and martial arts?", "options": ["Dadoji Konddeo", "Baji Prabhu Deshpande", "Tanaji Malusare", "Sant Tukaram"], "ans": "Dadoji Konddeo"},
        {"q": "5. Which region was granted to young Shivaji and his mother as a jagir (fiefdom) to administer?", "options": ["Satara and Sangli", "Kolhapur and Panhala", "Pune and Supe", "Nashik and Trimbak"], "ans": "Pune and Supe"},
        {"q": "6. Who did young Shivaji Maharaj marry in his early years at Pune in 1640?", "options": ["Maharani Soyarabai", "Maharani Putalabai", "Maharani Sakvarbai", "Maharani Saibai"], "ans": "Maharani Saibai"},
        {"q": "7. What was the name of the palace built in Pune for Rajmata Jijabai and young Shivaji Maharaj to reside in?", "options": ["Shaniwar Wada", "Lal Mahal", "Vishrambaug Wada", "Bhide Wada"], "ans": "Lal Mahal"},
        {"q": "8. Before settling in the Pune jagir, where did young Shivaji and Rajmata Jijabai stay for a few years with Shahaji Raje?", "options": ["Agra", "Bijapur", "Bangalore (Bengaluru)", "Golconda"], "ans": "Bangalore (Bengaluru)"},
        {"q": "9. What symbolic act did young Shivaji and Rajmata Jijabai perform to restore prosperity and confidence in the people of Pune, which had been previously devastated by enemy forces?", "options": ["Built a new defensive wall around the city", "Distributed gold coins to every farming family", "Plowed the barren land with a golden plough", "Planted 1,000 banyan trees across the jagir"], "ans": "Plowed the barren land with a golden plough"},
        {"q": "10. What language was chosen for young Shivaji Maharaj’s Royal Seal (Rajmudra), setting his administration apart from the Persian-dominated courts of the time?", "options": ["Persian", "Sanskrit", "Marathi", "Urdu"], "ans": "Sanskrit"},
    ],
    "Oath": [
        {"q": "Shivaji Maharaj pledged his life to establish Hindavi Swarajya at Raireshwar. If you were to take a similar lifelong oath today—whether for your country, your education, or your family—what would it be, and why?", "type": "descriptive"}
    ],
    "Torna": [
        {"q": "1. Which was the first fort captured by Shivaji Maharaj?", "options": ["Rajgad", "Torna", "Sinhagad", "Shivneri"], "ans": "Torna"},
        {"q": "2. At what age did Shivaji Maharaj capture Torna?", "options": ["14 years", "16 years", "21 years", "25 years"], "ans": "16 years"},
        {"q": "3. In which year did Shivaji Maharaj capture Torna?", "options": ["1630", "1640", "1646", "1656"], "ans": "1646"},
        {"q": "4. Before Torna, which kingdom held control over the fort?", "options": ["Mughals", "Bijapur Sultanate (Adil Shahi)", "Ahmadnagar Sultanate", "Marathas"], "ans": "Bijapur Sultanate (Adil Shahi)"},
        {"q": "5. How did Shivaji Maharaj capture Torna?", "options": ["Through a fierce battle", "By persuading the fort commander strategically", "Using large siege engines", "It was gifted to him"], "ans": "By persuading the fort commander strategically"},
        {"q": "6. What new name did Shivaji Maharaj give to Torna?", "options": ["Pratapgad", "Vishalgad", "Prachandagad", "Lohagad"], "ans": "Prachandagad"},
        {"q": "7. What was found at Torna during fortifications?", "options": ["Ancient scriptures", "Secret weapons", "Immense treasure", "A new spring"], "ans": "Immense treasure"},
        {"q": "8. Who helped Shivaji Maharaj in the capture of Torna?", "options": ["Tanhaji Malusare", "Baji Prabhu Deshpande", "Yesaji Kank", "All of the above"], "ans": "All of the above"},
        {"q": "9. Which nearby fort did Shivaji build using the wealth found at Torna?", "options": ["Raigad", "Sinhagad", "Rajgad", "Purandar"], "ans": "Rajgad"},
        {"q": "10. Torna fort is located near which prominent peak?", "options": ["Kalsubai", "Raigad", "Pratapgad", "Junnar"], "ans": "Junnar"},
    ],
}


# --- INITIALIZE / RESET SESSION STATE ---
def init_or_reset_state(keep_player=False):
    existing_player = st.session_state.get("player_name", "") if keep_player else ""

    prefixes = ("guess_", "ch_", "Early_Years_", "Torna_", "Oath_", "Lineage_", "Weapons_", "weapon_form_")
    for key in list(st.session_state.keys()):
        if key.startswith(prefixes) or "answer" in key or "input" in key:
            del st.session_state[key]

    st.session_state.scores = {"Weapons": 0, "Lineage": 0, "Early_Years": 0, "Oath": 0, "Torna": 0}
    st.session_state.player_name = existing_player
    st.session_state.current_page = "Level_Menu" if existing_player else "Introduction"
    st.session_state.weapon_guess_index = 0

    for chapter in questions.keys():
        st.session_state[f"{chapter}_submitted"] = False
        st.session_state[f"{chapter}_check_unattempted"] = False


# Ensure global safeguards exist
if "initialized" not in st.session_state or "current_page" not in st.session_state:
    init_or_reset_state()
    st.session_state.initialized = True

if "weapon_guess_index" not in st.session_state:
    st.session_state.weapon_guess_index = 0


# --- CALLBACK FUNCTIONS ---
def navigate_to(page_name):
    st.session_state.current_page = page_name


def retry_chapter(chapter_key):
    st.session_state.scores[chapter_key] = 0
    st.session_state[f"{chapter_key}_submitted"] = False
    st.session_state[f"{chapter_key}_check_unattempted"] = False
    st.session_state.pop(f"{chapter_key}_user_answers", None)
    st.session_state.pop(f"{chapter_key}_saved_answers", None)

    if chapter_key == "Weapons":
        st.session_state.weapon_guess_index = 0
        for i in range(len(questions[chapter_key])):
            st.session_state.pop(f"guess_{i}", None)
    elif chapter_key == "Lineage":
        for blank in questions["Lineage"][0]["blanks"]:
            st.session_state.pop(f"ch_{blank['id']}", None)
            st.session_state.pop(f"ch_{blank['id']}_locked", None)
    elif chapter_key == "Oath":
        st.session_state.pop(f"{chapter_key}_input", None)
        st.session_state.pop(f"{chapter_key}_answer", None)
    else:
        for i in range(len(questions.get(chapter_key, []))):
            st.session_state.pop(f"{chapter_key}_{i}", None)
            st.session_state.pop(f"{chapter_key}_{i}_locked", None)


# --- LEFT SIDEBAR: PROFILE & DECORATIVE SCOREBOARD ---
if st.session_state.player_name:
    safe_name = html.escape(st.session_state.player_name.upper())

    if st.sidebar.button("🔄 Reclaim Swarajya", type="secondary", width="stretch"):
        init_or_reset_state(keep_player=True)
        st.rerun()
    if st.sidebar.button("👤 New Warrior", type="secondary", width="stretch"):
        init_or_reset_state(keep_player=False)
        st.rerun()
    st.sidebar.write("---")

    st.sidebar.markdown(
        f"""
    <div style="background-color: #ffeedc; padding: 15px; border-radius: 15px; border: 3px solid #ff9933; text-align: center; margin-bottom: 20px;">
        <div style='color: #cc5200; text-align: center; font-size: 28px; font-weight: 900; margin: 0;'>🛡️ WARRIOR</div>
        <div style='text-align: center; color: #333; font-weight: 900; font-size: 24px; margin: 5px 0 0 0;'>{safe_name}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    st.sidebar.markdown(
        "<div style='color: #0066cc; text-align: center; font-weight: 900; font-size: 22px; background-color: #e6f2ff; border-radius: 10px; padding: 8px 5px; margin-bottom: 12px;'>🌟 MY PROUD WINS 🌟</div>",
        unsafe_allow_html=True,
    )

    total_lineage = len(questions["Lineage"][0]["blanks"])
    total_early_years = len(questions["Early_Years"])
    total_weapons = len(questions["Weapons"])
    total_torna = len(questions["Torna"])

    def score_box(emoji, title, score, total, bg, border):
        st.sidebar.markdown(
            f"""
        <div style="background-color: {bg}; padding: 10px; border-radius: 10px; border: 2px solid {border}; margin-bottom: 10px;">
            <div style="font-size: 16px; font-weight: bold; color: #333; margin-bottom: 5px;">{emoji} {title}</div>
            <div style="font-size: 20px; font-weight: 900; color: {border}; text-align: right;">{score} / {total}</div>
        </div>
        """,
            unsafe_allow_html=True,
        )

    score_box("👑", "Family of Bhosales", st.session_state.scores.get("Lineage", 0), total_lineage, "#fff0b3", "#7A4900")
    score_box("👑", "Birth of a Lion", st.session_state.scores.get("Early_Years", 0), total_early_years, "#e6f2ff", "#0066cc")
    score_box("🗡️", "Guess the Weapon", st.session_state.scores.get("Weapons", 0), total_weapons, "#e6ffe6", "#009933")

    oath_status = "Done ✅" if st.session_state.get("Oath_submitted") else "-"
    st.sidebar.markdown(
        f"""
    <div style="background-color: #ffe6e6; padding: 10px; border-radius: 10px; border: 2px solid #cc0000; margin-bottom: 10px;">
        <div style="font-size: 16px; font-weight: bold; color: #333; margin-bottom: 5px;">🔥 Oath of Swarajya</div>
        <div style="font-size: 20px; font-weight: 900; color: #cc0000; text-align: right;">{oath_status}</div>
    </div>
    """,
        unsafe_allow_html=True,
    )

    score_box("⛰️", "Capture of Torna", st.session_state.scores.get("Torna", 0), total_torna, "#f2e6ff", "#6600cc")


def render_mobile_hud():
    if st.session_state.player_name:
        safe_name = html.escape(st.session_state.player_name.upper())
        earned = (
            st.session_state.scores.get("Lineage", 0)
            + st.session_state.scores.get("Early_Years", 0)
            + st.session_state.scores.get("Weapons", 0)
            + st.session_state.scores.get("Torna", 0)
        )
        possible = (
            len(questions["Lineage"][0]["blanks"])
            + len(questions["Early_Years"])
            + len(questions["Weapons"])
            + len(questions["Torna"])
        )
        st.markdown(
            f"""
            <div class="mobile-hud">
                <div class="mobile-hud-top">🛡️ {safe_name} &nbsp;|&nbsp; 🌟 Score: {earned} / {possible}</div>
                <div class="mobile-hud-tip">Tap top-left ≫ for Proud Wins, Reclaim Swarajya &amp; New Warrior</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


# --- HELPER TO RENDER COMPACT LEVEL CARDS ---
def render_level_card(title, subtitle, icon, bg_color, border_color, target_page, button_label="PLAY", text_color=None):
    title_color = text_color or border_color
    subtitle_html = (
        f'<div class="level-card-subtitle">📅 {subtitle}</div>'
        if subtitle
        else ""
    )

    st.markdown(
        f"""
    <div class="level-card" style="background-color: {bg_color}; border: 4px solid {border_color};">
        <div class="level-card-icon">{icon}</div>
        <div class="level-card-title" style="color: {title_color};">{title}</div>
        {subtitle_html}
    </div>
    """,
        unsafe_allow_html=True,
    )
    st.button(button_label, key=f"btn_{target_page}", type="secondary", on_click=navigate_to, args=(target_page,), width="stretch")
    st.markdown("<br>", unsafe_allow_html=True)


# --- LEVEL MENU RENDERER ---
def render_level_menu():
    st.markdown('<div class="main-title">📜 Choose Your Adventure Level!</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        render_level_card("Family of Bhosales", "15th to 17th Century", "👑", "#fff0b3", "#7A4900", "Lineage", "📜 Discover")
    with col2:
        render_level_card("Guess the Weapon", "", "🗡️", "#e6ffe6", "#009933", "Weapons", "⚔️ Sharpen Your Strategy")
    with col3:
        render_level_card("Capture of Torna", "Year 1646", "⛰️", "#f2e6ff", "#6600cc", "Torna", "🚩 March to Win")

    st.markdown("<div style='height: 10px;'></div>", unsafe_allow_html=True)

    _, col4, col5, _ = st.columns([1, 2, 2, 1])
    with col4:
        render_level_card("Birth of a Lion", "1630 - 1645", "👑", "#e6f2ff", "#0066cc", "Early_Years", "🦁 Be Curious")
    with col5:
        render_level_card("Oath of Swarajya", "Year 1645", "🔥", "#ffe6e6", "#cc0000", "Oath", "🔥 It's All Yours")

    # --- SECRETS OF SWARAJYA SECTION (FUN FACTS ROW) ---
    st.markdown("<hr style='border: 2px dashed #ff9933; margin: 30px 0 20px 0;'>", unsafe_allow_html=True)
    st.markdown(
        "<div class='secrets-heading'>✨ Secrets of Swarajya ✨</div>",
        unsafe_allow_html=True,
    )

    _, ff1, ff2, _ = st.columns([1, 2, 2, 1])
    with ff1:
        st.button("⭐ True Wealth", key="ff_wealth", width="stretch", type="secondary", on_click=navigate_to, args=("Fun_Fact",))
    with ff2:
        st.button("⭐ Afzal Khan Strategy", key="ff_afzal", width="stretch", type="secondary", on_click=navigate_to, args=("Fun_Fact_Afzal",))


# --- WEAPONS LEVEL RENDERER ---
def render_weapon_guess(chapter_key):
    total_weapons = len(questions[chapter_key])
    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state:
        st.session_state[saved_key] = {}

    # Skip past any weapons already answered
    while (
        st.session_state.weapon_guess_index < total_weapons
        and st.session_state.weapon_guess_index in st.session_state[saved_key]
    ):
        st.session_state.weapon_guess_index += 1

    if st.session_state.weapon_guess_index >= total_weapons:
        st.session_state[f"{chapter_key}_submitted"] = True
        score = st.session_state.scores[chapter_key]
        st.success(f"🎉 Awesome job {st.session_state.player_name}! You guessed {score} out of {total_weapons} weapons correctly.")
        st.balloons()

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Try Guessing Again", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")
        return

    idx = st.session_state.weapon_guess_index
    q_data = questions[chapter_key][idx]
    st.markdown(f"<h3 style='color: #0066cc;'>Question {idx + 1} of {total_weapons}</h3>", unsafe_allow_html=True)
    st.markdown(f"**{q_data['label']}**")

    img_bytes = load_asset_bytes(q_data["image_path"])
    if img_bytes is not None:
        st.image(img_bytes, width=300)
    else:
        st.warning(f"⚠️ Image '{q_data['image_path']}' not found in the directory.")

    with st.form(key=f"weapon_form_{idx}", border=False):
        col_input, col_submit = st.columns([3, 7], vertical_alignment="bottom")
        user_guess = col_input.text_input(
            "Type your guess here:",
            key=f"guess_{idx}",
            placeholder="e.g., wagh nakh",
            autocomplete="off",
        )
        submit_guess = col_submit.form_submit_button("Submit Guess", type="primary")

    if submit_guess:
        cleaned_guess = user_guess.strip()
        if not cleaned_guess:
            st.warning("Please enter a guess.")
            return

        st.session_state[saved_key][idx] = cleaned_guess
        st.session_state.scores[chapter_key] = sum(
            1
            for q_idx, guess in st.session_state[saved_key].items()
            if guess.lower() in questions[chapter_key][q_idx]["answers"]
        )

        normalized_guess = cleaned_guess.lower()
        if normalized_guess in q_data["answers"]:
            st.success(f"✅ Correct! It is indeed a **{normalized_guess.title()}**.")
        else:
            st.error(f"❌ Well Tried, but the correct answer is **{q_data['answers'][0].title()}**.")

        time.sleep(2)
        st.session_state.weapon_guess_index = idx + 1
        st.rerun()


# --- LINEAGE LEVEL RENDERER (INSTANT FEEDBACK + SUBMIT RESULT PAGE) ---
def render_lineage(chapter_key):
    q_data = questions[chapter_key][0]
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)
    check_unattempted = st.session_state.get(f"{chapter_key}_check_unattempted", False)

    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state:
        st.session_state[saved_key] = {}

    if not is_submitted:
        st.markdown(f"**{q_data['q']}**")

        image_filename = "Shivaji_Family_Tree2.png"
        img_bytes = load_asset_bytes(image_filename)
        if img_bytes is not None:
            st.image(
                img_bytes,
                width="stretch",
                caption="Fill in the blanks based on the tree above (tap fullscreen icon to zoom on mobile).",
            )
        else:
            st.warning(f"⚠️ '{image_filename}' not found in the directory.")

        st.write("---")

        score = 0
        unattempted = []

        for idx, blank in enumerate(q_data["blanks"], start=1):
            blank_id = blank["id"]
            state_key = f"ch_{blank_id}"
            saved_val = st.session_state[saved_key].get(blank_id)

            if saved_val is None:
                user_val = st.text_input(
                    blank["label"],
                    key=state_key,
                    placeholder="Type your answer and press Enter",
                    autocomplete="off",
                )
                if user_val.strip():
                    st.session_state[saved_key][blank_id] = user_val.strip()
                    st.session_state.scores[chapter_key] = sum(
                        1
                        for b in q_data["blanks"]
                        if st.session_state[saved_key].get(b["id"], "").lower() in b["ans"]
                    )
                    st.rerun()
                else:
                    unattempted.append(f"#{idx}")
                    if check_unattempted:
                        st.warning("⚠️ Not Attempted")
            else:
                st.text_input(
                    blank["label"],
                    value=saved_val,
                    key=f"{state_key}_locked",
                    disabled=True,
                )
                if saved_val.lower() in blank["ans"]:
                    score += 1
                    st.success(f"✅ Correct! ({saved_val})")
                else:
                    st.error(f"❌ Well Tried, but the correct answer is **{blank['ans'][0].title()}**.")

        st.session_state.scores[chapter_key] = score

        if st.button("Submit Answers", type="primary", width="stretch"):
            if unattempted:
                st.session_state[f"{chapter_key}_check_unattempted"] = True
                st.warning(f"⚠️ Please attempt all blanks before submitting! Not attempted: {', '.join(unattempted)}")
                st.rerun()
            else:
                st.session_state[f"{chapter_key}_check_unattempted"] = False
                st.session_state[f"{chapter_key}_submitted"] = True
                st.rerun()
    else:
        score = st.session_state.scores[chapter_key]
        st.success(f"🎉 You got {score} out of {len(q_data['blanks'])} correct!")
        st.info("Verified Answers: Mother (Jijabai), Brother (Sambhaji), Wife (Putalabai/Sakvarbai), Elder Son (Sambhaji), Grandson (Shahu)")
        if score >= 4:
            st.balloons()

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Try Again", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- REUSABLE MCQ QUIZ RENDERER (INSTANT FEEDBACK + SUBMIT RESULT PAGE) ---
def render_quiz(chapter_key):
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)
    check_unattempted = st.session_state.get(f"{chapter_key}_check_unattempted", False)
    total_q = len(questions[chapter_key])

    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state:
        st.session_state[saved_key] = {}

    if not is_submitted:
        score = 0
        unattempted = []

        for i, q in enumerate(questions[chapter_key]):
            st.markdown(f"**{q['q']}**")
            bold_options = [f"**{opt}**" for opt in q["options"]]
            state_key = f"{chapter_key}_{i}"
            saved_ans = st.session_state[saved_key].get(i)

            if saved_ans is None:
                ans = st.radio(
                    f"Options for Q{i + 1}",
                    bold_options,
                    key=state_key,
                    index=None,
                    label_visibility="collapsed",
                )
                if ans is not None:
                    st.session_state[saved_key][i] = ans
                    st.session_state.scores[chapter_key] = sum(
                        1
                        for idx, qq in enumerate(questions[chapter_key])
                        if st.session_state[saved_key].get(idx, "").replace("**", "") == qq["ans"]
                    )
                    st.rerun()
                else:
                    unattempted.append(f"Q{i + 1}")
                    if check_unattempted:
                        st.warning("⚠️ Not Attempted")
            else:
                locked_index = bold_options.index(saved_ans) if saved_ans in bold_options else None
                st.radio(
                    f"Options for Q{i + 1}",
                    bold_options,
                    key=f"{state_key}_locked",
                    index=locked_index,
                    label_visibility="collapsed",
                    disabled=True,
                )
                clean_ans = saved_ans.replace("**", "")
                if clean_ans == q["ans"]:
                    score += 1
                    st.success(f"✅ Correct! **{q['ans']}**")
                else:
                    st.error(f"❌ Well Tried, but the correct answer is **{q['ans']}**.")
            st.write("")

        st.session_state.scores[chapter_key] = score

        if st.button("Submit Answers", type="primary", width="stretch"):
            if unattempted:
                st.session_state[f"{chapter_key}_check_unattempted"] = True
                st.warning(f"⚠️ Please answer all questions before submitting! Not attempted: {', '.join(unattempted)}")
                st.rerun()
            else:
                st.session_state[f"{chapter_key}_check_unattempted"] = False
                st.session_state[f"{chapter_key}_submitted"] = True
                st.rerun()
    else:
        score = st.session_state.scores[chapter_key]
        if score >= 7:
            st.success(f"🎯 Excellent job! You scored {score}/{total_q}.")
            st.balloons()
        else:
            st.warning(f"You scored {score}/{total_q}. Review the history and try again to improve your score!")

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Retake Quiz", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- OATH RENDERER (DESCRIPTIVE) ---
def render_descriptive_chapter(chapter_key):
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)
    q = questions[chapter_key][0]["q"]
    st.markdown(f"**{q}**")

    if not is_submitted:
        ans = st.text_area("Write your Oath:", key=f"{chapter_key}_input", height=150, placeholder="I pledge to...")
        if st.button("Seal the Oath", type="primary", width="stretch"):
            if len(ans.strip()) < 5:
                st.warning("Please write a few meaningful words to seal your oath!")
            else:
                st.session_state[f"{chapter_key}_answer"] = ans.strip()
                st.session_state[f"{chapter_key}_submitted"] = True
                st.rerun()
    else:
        st.success("✅ Your solemn oath has been recorded in the annals of history!")
        st.info(f"**Your Oath:**\n\n_{st.session_state.get(f'{chapter_key}_answer', '')}_")
        st.balloons()

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Re-write Oath", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- PAGE ROUTING LOGIC (SINGLE-SLOT CLEAN TRANSITION) ---
set_background("shivaji2.jpg")
page_slot = st.empty()

if st.session_state.get("_last_rendered_page") != st.session_state.current_page:
    page_slot.empty()
    time.sleep(0.05)  # Flushes the cleared slot to the browser before drawing the new page
    st.session_state._last_rendered_page = st.session_state.current_page

with page_slot.container():
    if st.session_state.current_page == "Introduction":
        # Style the form container itself as the yellow box so inputs stay inside it
        st.markdown(
            """
            <style>
            div[data-testid="stForm"] {
                background-color: #fff0b3;
                padding: 25px;
                border-radius: 15px;
                border: 3px solid #e6b800;
                box-shadow: 0px 4px 12px rgba(0,0,0,0.15);
            }
            @media (max-width: 640px) {
                div[data-testid="stForm"] {
                    padding: 16px !important;
                }
            }
            </style>
            """,
            unsafe_allow_html=True,
        )
        st.markdown('<div class="main-title intro-title">🚩 Welcome to Swarajya Quest! 🚩</div>', unsafe_allow_html=True)
        st.markdown(
            """
        <div class="intro-subtitle">
            Step back in time to the 16th-17th century! Test your knowledge, guess ancient weapons, and learn about India's greatest warrior king... <br><span class="intro-highlight">Chhatrapati Shivaji Maharaj</span>
        </div>
        """,
            unsafe_allow_html=True,
        )

        _, col_center, _ = st.columns([1, 2, 1])
        with col_center:
            with st.form("warrior_name_form"):
                name_input = st.text_input("✍️ Enter your Warrior Name to begin:", placeholder="e.g., Shurveer", autocomplete="off")
                start_btn = st.form_submit_button("🚀 Start the Quest!", type="primary", width="stretch")
                if start_btn:
                    if name_input.strip():
                        st.session_state.player_name = name_input.strip()
                        navigate_to("Level_Menu")
                        st.rerun()
                    else:
                        st.warning("Please enter a name to start the quest!")

        # Bottom-left credit on the Introduction panel
        st.markdown(
            """
            <div class="credit-text">
                Designed and conceived by Arya Kanikdale
            </div>
            """,
            unsafe_allow_html=True,
        )

    elif st.session_state.current_page == "Level_Menu":
        render_mobile_hud()
        with st.container(key="page_Level_Menu"):
            render_level_menu()

    # --- FUN FACT PAGE (TRUE WEALTH) ---
    elif st.session_state.current_page == "Fun_Fact":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_ff", on_click=navigate_to, args=("Level_Menu",))

        st.markdown(
            """<div class="fun-fact-card" style="background-color: rgba(255, 250, 240, 0.95); border: 5px solid #d4af37;">
<div class="fun-fact-title" style="color: #b8860b;">👑 The Wealth of a True King 👑</div>
<div class="fun-fact-subtitle" style="color: #8b0000;">"Why don't we see golden thrones or luxurious palaces of Shivaji Maharaj?"</div>
<div class="fun-fact-body">
<p><span class="fun-fact-dropcap" style="color: #d4af37;">S</span>hivaji Maharaj used the kingdom's money very differently from many other rulers of his time. While some kings spent large amounts of wealth on luxurious palaces, gold thrones, expensive jewellery, and personal comfort, Shivaji Maharaj believed that the treasury belonged to the people.</p>
<p>Whenever Swarajya gained wealth or captured an enemy's treasure, Maharaj did not use it for himself. Instead, he spent the money to help the public. He provided grains and seeds to farmers, built irrigation systems, and gave support to people during droughts and difficult times.</p>
<p>Rather than building grand palaces, he used the kingdom's resources to build and repair forts. These forts protected the people and helped defend Swarajya from enemies. He also made sure that soldiers, workers, and craftsmen received fair salaries directly from the treasury instead of giving large land grants to a few powerful people.</p>
<p class="fun-fact-highlight" style="color: #b8860b;">Samarth Ramdas Swami had told Shivaji Maharaj that <em>"the swaraj/kingdom belong to the people, you are not the owner of empire but just a caretaker."</em> Shivaji Maharaj always remembered this and ruled his kingdom that way.</p>
<div class="fun-fact-quote-box" style="background-color: #fff8dc; border-left: 8px solid #d4af37;">
<p class="fun-fact-quote-text" style="color: #8b0000;">"For Shivaji Maharaj, the greatness of a king was not measured by wealth or luxury. He believed that a ruler's true success came from the safety, prosperity, and happiness of his people."</p>
</div>
</div>
</div>""",
            unsafe_allow_html=True,
        )

    # --- FUN FACT PAGE (AFZAL KHAN STRATEGY) ---
    elif st.session_state.current_page == "Fun_Fact_Afzal":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_ff_afzal", on_click=navigate_to, args=("Level_Menu",))

        st.markdown(
            """<div class="fun-fact-card" style="background-color: rgba(255, 245, 245, 0.95); border: 5px solid #b30000;">
<div class="fun-fact-title" style="color: #800000;">⚔️ The Master Strategist ⚔️</div>
<div class="fun-fact-subtitle" style="color: #cc0000;">"The Aftermath of Afzal Khan Vadh"</div>
<div class="fun-fact-body">
<p><span class="fun-fact-dropcap" style="color: #b30000;">W</span>hen Shivaji Maharaj killed Afzal Khan, he didn't waste time in celebrating its joy.</p>
<p>Instead, steady post-planning was already done, and till the people could get out of the shock, he captured many forts and expanded his Swaraj!</p>
<div class="fun-fact-quote-box" style="background-color: #ffe6e6; border-left: 8px solid #b30000;">
<p class="fun-fact-quote-text" style="color: #800000;">"Isn't this inspiring? True leaders focus on the next victory, not just the last one."</p>
</div>
</div>
</div>""",
            unsafe_allow_html=True,
        )

    elif st.session_state.current_page == "Weapons":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_wep", on_click=navigate_to, args=("Level_Menu",))
        st.markdown('<div class="level-title">🗡️ Guess the Weapon</div>', unsafe_allow_html=True)
        render_weapon_guess("Weapons")

    elif st.session_state.current_page == "Lineage":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_lin", on_click=navigate_to, args=("Level_Menu",))
        st.markdown('<div class="level-title">👑 Family of Bhosales</div>', unsafe_allow_html=True)
        render_lineage("Lineage")

    elif st.session_state.current_page == "Early_Years":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_ey", on_click=navigate_to, args=("Level_Menu",))
        st.markdown('<div class="level-title">👑 Birth of a Lion</div>', unsafe_allow_html=True)
        render_quiz("Early_Years")

    elif st.session_state.current_page == "Oath":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_oath", on_click=navigate_to, args=("Level_Menu",))
        st.markdown('<div class="level-title">🔥 Your Oath of Swarajya</div>', unsafe_allow_html=True)
        render_descriptive_chapter("Oath")

    elif st.session_state.current_page == "Torna":
        render_mobile_hud()
        st.button("🔙 Back to Map", key="back_torna", on_click=navigate_to, args=("Level_Menu",))
        st.markdown('<div class="level-title">⛰️ The Capture of Torna</div>', unsafe_allow_html=True)
        render_quiz("Torna")

    if st.session_state.current_page != "Introduction":
        st.markdown(
            """
            <div class="app-footer">
                Designed and conceived by Arya Kanikdale
            </div>
            """,
            unsafe_allow_html=True,
        )
'''

ast.parse(code)
with open("Shivaji_Maharaj_Game_T0.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Syntax verified. Lines written:", len(code.splitlines()))
