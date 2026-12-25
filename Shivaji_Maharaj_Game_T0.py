import streamlit as st
import streamlit.components.v1 as components
import base64
import html
import os
import random
import re
from datetime import datetime
import time

# Configure the page
st.set_page_config(
    page_title="Swarajya Quest — Legend of Shivaji Maharaj",
    page_icon="🗡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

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


def normalize_text(text):
    """Lowercase, strip punctuation, and collapse whitespace for forgiving answer matching."""
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.strip().lower())
    return re.sub(r"\s+", " ", cleaned).strip()


def matches_any_answer(user_text, accepted_list):
    norm_user = normalize_text(user_text)
    if not norm_user:
        return False
    accepted_norms = {normalize_text(ans) for ans in accepted_list}
    return norm_user in accepted_norms


# --- QUESTION BANK WITH HINTS & HISTORICAL LORE ---
questions = {
    "Weapons": [
        {
            "id": "wagh_nakh",
            "image_path": "wagh_nakh.png",
            "answers": ["wagh nakh", "wagh-nakh", "tiger claws", "waghnakh"],
            "label": "Can you identify this iconic weapon used for close-quarters combat?",
            "hint": "Its Marathi name literally means 'Tiger Claws' — concealed over the knuckles.",
            "fact": "Wagh Nakh ('Tiger Claws') consists of four or five curved steel claws mounted on a crossbar with finger rings, famously used by Shivaji Maharaj in his historic 1659 encounter with Afzal Khan at Pratapgad.",
        },
        {
            "id": "khanjir",
            "image_path": "khanjir.png",
            "answers": ["khanjir", "khanjar", "dagger", "curved dagger"],
            "label": "What kind of sharp, curved weapon is this?",
            "hint": "A short, curved double-edged dagger worn at the waist; starts with 'K'.",
            "fact": "The Khanjir (or Khanjar) was a curved, double-edged dagger favored for swift close-range defense and often crafted with ornate hilts for royal Maratha commanders.",
        },
        {
            "id": "dandpatta",
            "image_path": "dandpatta.png",
            "answers": ["dandpatta", "danda patta", "patta", "gauntlet sword", "sword", "gauntlet", "guantlet"],
            "label": "Identify this unique long-bladed weapon featuring a gauntlet handle.",
            "hint": "Known in English as a 'Gauntlet Sword'; in Marathi it is called 'Dand...'",
            "fact": "The Dandpatta (Gauntlet Sword) protected the warrior's forearm while extending reach on horseback. Baji Prabhu Deshpande famously wielded two Dandpattas at the Battle of Pavan Khind.",
        },
        {
            "id": "bichwa",
            "image_path": "bichwa.png",
            "answers": ["bichwa", "bichhwa", "scorpion's sting", "scorpion sting", "bichua", "dagger"],
            "label": "This dagger is designed to mimic a certain venomous creature. What is it called?",
            "hint": "Named after the Marathi/Hindi word for a scorpion ('Bichhu')!",
            "fact": "The Bichwa ('Scorpion's Sting') had a looped hilt and a double-curved blade that could be easily hidden inside a sleeve, making it a trusted backup weapon for Maratha scouts.",
        },
        {
            "id": "firangi",
            "image_path": "firangi.png",
            "answers": ["firangi", "phirangi", "straight sword", "sword"],
            "label": "This is a straight, often imported-blade sword. Name it.",
            "hint": "Its name came from the word used for European traders who brought straight steel blades; starts with 'F' or 'Ph'.",
            "fact": "The Firangi combined long, flexible European steel blades with traditional Indian basket hilts, giving Maratha cavalrymen both slicing power and strong thrusting reach.",
        },
        {
            "id": "katara",
            "image_path": "katara.png",
            "answers": ["katara", "katar", "punch dagger", "kattari", "dagger"],
            "label": "Identify this distinct type of push dagger, known for its H-shaped handle.",
            "hint": "A punch dagger held like a fist — starts with 'Kat...'.",
            "fact": "The Katara (Katar) transfers the full force of a punch straight through its H-shaped grip into a thick armor-piercing triangular blade.",
        },
    ],
    "Lineage": [
        {
            "q": "Analyze the royal family tree shown below. Pick and drop each Royal Name Seal into its matching Drop Zone, then click Submit Answers to see your matches turn Green or Red!",
            "type": "match_the_pair",
            "blanks": [
                {
                    "id": "mother",
                    "label": "1. Labeled 'MOTHER'",
                    "slot_title": "MOTHER",
                    "era_tag": "Generation I • Guiding Light",
                    "pair_name": "Jijabai Bhosale",
                    "pair_meta": "1598 – 1674",
                    "ans": ["jijabai", "jijau", "jijamata", "jija bai", "rajmata jijabai", "jijabai bhosale"],
                    "hint": "Revered as Rajmata — the visionary mother who inspired the dream of Swarajya.",
                    "fact": "Rajmata Jijabai (1598–1674) shaped Shivaji Maharaj's character with stories from the Ramayana and Mahabharata and guided Swarajya's administration from Pune.",
                },
                {
                    "id": "brother",
                    "label": "2. Labeled 'BROTHER'",
                    "slot_title": "BROTHER",
                    "era_tag": "Generation II • Elder Sibling",
                    "pair_name": "Sambhaji Shahaji Bhosale",
                    "pair_meta": "1623 – 1654",
                    "ans": ["sambhaji bhosale", "sambhaji", "sambhaji shahaji", "sambhaji shahaji bhosale", "sambhajiraje", "sambhaji raje"],
                    "hint": "Shivaji Maharaj's elder brother — shares his first name with Shivaji Maharaj's own eldest son and lived with Shahaji Raje in Bangalore!",
                    "fact": "Sambhaji Shahaji Bhosale (1623–1654), elder brother of Shivaji Maharaj, lived with Shahaji Raje in Bangalore and was martyred bravely during the siege of Kanakagiri in 1654.",
                },
                {
                    "id": "wife3",
                    "label": "3. Labeled 'ANOTHER WIFE'",
                    "slot_title": "ANOTHER WIFE",
                    "era_tag": "Generation II • Royal Queen",
                    "pair_name": "Putalabai Bhosale",
                    "pair_meta": "Bhosale Royal Household",
                    "ans": [
                        "putalabai", "putala bai", "putalabai bhosale", "putalaraje", "kashibai",
                        "saguna bai", "sagunabai", "gunavanta bai", "gunavantabai",
                        "sakvar bai", "sakvarbai",
                    ],
                    "hint": "One of Shivaji Maharaj's devoted queens alongside Maharani Saibai and Maharani Soyarabai (such as Maharani Putalabai or Maharani Sakvarbai).",
                    "fact": "Alongside Maharani Saibai and Maharani Soyarabai, queens such as Maharani Putalabai, Maharani Sakvarbai, and Maharani Kashibai were revered members of the royal Bhosale household.",
                },
                {
                    "id": "elder_son",
                    "label": "4. Labeled 'ELDER SON'",
                    "slot_title": "ELDER SON",
                    "era_tag": "Generation III • Royal Heir",
                    "pair_name": "Chhatrapati Sambhaji Maharaj",
                    "pair_meta": "1657 – 1689",
                    "ans": ["sambhaji maharaj", "sambhaji", "chhatrapati sambhaji", "chhatrapati sambhaji maharaj", "sambhajiraje", "sambhaji raje"],
                    "hint": "The second Chhatrapati of the Maratha Empire, renowned as a fearless warrior and Sanskrit scholar.",
                    "fact": "Chhatrapati Sambhaji Maharaj (1657–1689) was a brilliant scholar who authored 'Budhabhushanam' and fiercely defended Swarajya against the Mughal Empire.",
                },
                {
                    "id": "grandson",
                    "label": "5. Labeled 'SON OF ELDER SON'",
                    "slot_title": "SON OF ELDER SON",
                    "era_tag": "Generation IV • Royal Grandson",
                    "pair_name": "Chhatrapati Shahu Maharaj",
                    "pair_meta": "1682 – 1749",
                    "ans": ["shahu maharaj", "shahu", "chhatrapati shahu", "chhatrapati shahu maharaj", "shahuraje", "shahu raje"],
                    "hint": "The grandson of Shivaji Maharaj who later expanded the Maratha Empire across India; starts with 'Sh...'.",
                    "fact": "Chhatrapati Shahu Maharaj (1682–1749) led the Maratha confederacy from Satara during a period of remarkable expansion across the Indian subcontinent.",
                },
            ],
        }
    ],
    "Early_Years": [
        {
            "q": "1. Where was Shivaji Maharaj born?",
            "options": ["Raigad Fort", "Shivneri Fort", "Pratapgad Fort", "Purandar Fort"],
            "ans": "Shivneri Fort",
            "fact": "Shivneri Fort, located near Junnar in Pune district, was a natural hill fortress where Rajmata Jijabai stayed for safety before Shivaji's birth.",
        },
        {
            "q": "2. Which local deity was young Shivaji named after?",
            "options": ["Goddess Tulja Bhavani", "Goddess Mahalakshmi", "Goddess Shivai", "Goddess Ambabai"],
            "ans": "Goddess Shivai",
            "fact": "Rajmata Jijabai prayed at the temple of Goddess Shivai atop Shivneri Fort and lovingly named her newborn son 'Shivaji' after the deity.",
        },
        {
            "q": "3. In which year was Shivaji Maharaj born?",
            "options": ["1630", "1627", "1674", "1680"],
            "ans": "1630",
            "fact": "Chhatrapati Shivaji Maharaj was born on February 19, 1630 (Phalguna Vadya Tritiya, Shaka 1551), celebrated every year as Shiv Jayanti.",
        },
        {
            "q": "4. Who was the early teacher and administrator who mentored young Shivaji in administration and martial arts?",
            "options": ["Dadoji Konddeo", "Baji Prabhu Deshpande", "Tanaji Malusare", "Sant Tukaram"],
            "ans": "Dadoji Konddeo",
            "fact": "Dadoji Konddeo served as the chief administrator of Shahaji Raje's Pune jagir and helped oversee young Shivaji's training in governance, justice, and revenue management.",
        },
        {
            "q": "5. Which region was granted to young Shivaji and his mother as a jagir (fiefdom) to administer?",
            "options": ["Satara and Sangli", "Kolhapur and Panhala", "Pune and Supe", "Nashik and Trimbak"],
            "ans": "Pune and Supe",
            "fact": "The Pune and Supe jagir became the cradle of Swarajya, where young Shivaji bonded closely with the sturdy Mavala youths of the Sahyadri valleys.",
        },
        {
            "q": "6. Who did young Shivaji Maharaj marry in his early years at Pune in 1640?",
            "options": ["Maharani Soyarabai", "Maharani Putalabai", "Maharani Sakvarbai", "Maharani Saibai"],
            "ans": "Maharani Saibai",
            "fact": "Maharani Saibai (from the Nimbalkar family of Phaltan) was Shivaji Maharaj's first and chief queen, and the mother of Chhatrapati Sambhaji Maharaj.",
        },
        {
            "q": "7. What was the name of the palace built in Pune for Rajmata Jijabai and young Shivaji Maharaj to reside in?",
            "options": ["Shaniwar Wada", "Lal Mahal", "Vishrambaug Wada", "Bhide Wada"],
            "ans": "Lal Mahal",
            "fact": "Lal Mahal ('Red Palace') was constructed by Shahaji Raje in Pune around 1630 and was also the site of Shivaji Maharaj's daring 1663 night raid on Shaista Khan.",
        },
        {
            "q": "8. Before settling in the Pune jagir, where did young Shivaji and Rajmata Jijabai stay for a few years with Shahaji Raje?",
            "options": ["Agra", "Bijapur", "Bangalore (Bengaluru)", "Golconda"],
            "ans": "Bangalore (Bengaluru)",
            "fact": "In Bangalore, Shahaji Raje arranged royal teachers for young Shivaji in horse riding, fencing, Sanskrit, statecraft, and diplomacy before sending him to govern Pune.",
        },
        {
            "q": "9. What symbolic act did young Shivaji and Rajmata Jijabai perform to restore prosperity and confidence in the people of Pune, which had been previously devastated by enemy forces?",
            "options": [
                "Built a new defensive wall around the city",
                "Distributed gold coins to every farming family",
                "Plowed the barren land with a golden plough",
                "Planted 1,000 banyan trees across the jagir",
            ],
            "ans": "Plowed the barren land with a golden plough",
            "fact": "Plowing the war-torn soil of Pune with a golden plough was a powerful promise of peace and safety that encouraged displaced farmers and artisans to return home.",
        },
        {
            "q": "10. What language was chosen for young Shivaji Maharaj’s Royal Seal (Rajmudra), setting his administration apart from the Persian-dominated courts of the time?",
            "options": ["Persian", "Sanskrit", "Marathi", "Urdu"],
            "ans": "Sanskrit",
            "fact": "Crafted in Sanskrit, the Rajmudra proclaimed that Shivaji's seal would grow like the waxing crescent moon and shine exclusively for the welfare of the people.",
        },
    ],
    "Oath": [
        {
            "q": "Shivaji Maharaj pledged his life to establish Hindavi Swarajya at Raireshwar. If you were to take a similar lifelong oath today—whether for your country, your education, or your family—what would it be, and why?",
            "type": "descriptive",
        }
    ],
    "Torna": [
        {
            "q": "1. Which was the first fort captured by Shivaji Maharaj?",
            "options": ["Rajgad", "Torna", "Sinhagad", "Shivneri"],
            "ans": "Torna",
            "fact": "Towering at 1,403 meters in Pune district, Torna was the very first fort brought under the saffron banner of Swarajya.",
        },
        {
            "q": "2. At what age did Shivaji Maharaj capture Torna?",
            "options": ["14 years", "16 years", "21 years", "25 years"],
            "ans": "16 years",
            "fact": "Capturing a formidable mountain fortress at just 16 years old showed Shivaji Maharaj's extraordinary courage, planning, and leadership early in life.",
        },
        {
            "q": "3. In which year did Shivaji Maharaj capture Torna?",
            "options": ["1630", "1640", "1646", "1656"],
            "ans": "1646",
            "fact": "In 1646—just a year after the sacred Oath at Raireshwar—young Shivaji turned his dream of Swarajya into reality at Torna.",
        },
        {
            "q": "4. Before Torna, which kingdom held control over the fort?",
            "options": ["Mughals", "Bijapur Sultanate (Adil Shahi)", "Ahmadnagar Sultanate", "Marathas"],
            "ans": "Bijapur Sultanate (Adil Shahi)",
            "fact": "Torna lay under the Bijapur (Adil Shahi) Sultanate, whose ruler Mohammed Adil Shah was seriously ill at the time, creating a strategic window of opportunity.",
        },
        {
            "q": "5. How did Shivaji Maharaj capture Torna?",
            "options": [
                "Through a fierce battle",
                "By persuading the fort commander strategically",
                "Using large siege engines",
                "It was gifted to him",
            ],
            "ans": "By persuading the fort commander strategically",
            "fact": "Shivaji Maharaj valued human life and clever diplomacy—winning Torna through smart negotiation and local support without needless bloodshed.",
        },
        {
            "q": "6. What new name did Shivaji Maharaj give to Torna?",
            "options": ["Pratapgad", "Vishalgad", "Prachandagad", "Lohagad"],
            "ans": "Prachandagad",
            "fact": "Impressed by its massive sprawl and steep cliffs, Shivaji Maharaj renamed Torna 'Prachandagad', meaning 'The Gigantic Fort'.",
        },
        {
            "q": "7. What was found at Torna during fortifications?",
            "options": ["Ancient scriptures", "Secret weapons", "Immense treasure", "A new spring"],
            "ans": "Immense treasure",
            "fact": "Workers repairing the ramparts near the Menghai Devi temple uncovered buried pots overflowing with gold coins ('Mohurs'), hailed as a blessing for Swarajya.",
        },
        {
            "q": "8. Who helped Shivaji Maharaj in the capture of Torna?",
            "options": ["Tanhaji Malusare", "Baji Prabhu Deshpande", "Yesaji Kank", "All of the above"],
            "ans": "All of the above",
            "fact": "Loyal Mavala companions stood shoulder-to-shoulder with young Shivaji, turning small bands of local youths into an unstoppable force.",
        },
        {
            "q": "9. Which nearby fort did Shivaji build using the wealth found at Torna?",
            "options": ["Raigad", "Sinhagad", "Rajgad", "Purandar"],
            "ans": "Rajgad",
            "fact": "Using the treasure from Torna, Shivaji Maharaj fortified the neighboring Murumbdev hill and named it Rajgad ('King of Forts'), which served as Swarajya's capital for over 25 years.",
        },
        {
            "q": "10. Torna fort is located near which prominent peak?",
            "options": ["Kalsubai", "Raigad", "Pratapgad", "Junnar"],
            "ans": "Junnar",
            "fact": "Set high in the Sahyadri mountain range of Pune district, Torna's dramatic ridges and valleys made it an ideal natural stronghold for the young Swarajya movement.",
        },
    ],
}


# --- CREATIVE ROYAL DRAG-AND-DROP MATCH-THE-PAIR COMPONENT (STREAMLIT COMPONENTS V2) ---
LINEAGE_DND_HTML = """
<div id="royal-match-root" class="royal-match-root">
  <!-- Royal Bhosale Pure Pick-and-Drop Match-the-Pair Board -->
</div>
"""

LINEAGE_DND_CSS = """
* {
    box-sizing: border-box;
    user-select: none;
    -webkit-user-select: none;
}

.royal-match-root {
    position: relative;
    font-family: 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
    color: #2c1a0a;
    width: 100%;
    padding: 4px 2px 10px 2px;
}

.arena-shell {
    background: linear-gradient(180deg, #fffdf6 0%, #fff4d9 100%);
    border: 3px solid #d4af37;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 8px 24px rgba(122, 73, 0, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.85);
}

.arena-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 12px;
    margin-bottom: 14px;
    padding-bottom: 12px;
    border-bottom: 2px dashed #e2b857;
}

.arena-title-wrap {
    display: flex;
    flex-direction: column;
    gap: 3px;
}

.arena-title {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 21px;
    font-weight: 900;
    color: #7a2e00;
    margin: 0;
}

.arena-tip {
    font-size: 13px;
    font-weight: 700;
    color: #6b4c22;
    margin: 0;
}

.arena-controls {
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}

.match-counter {
    background: #ffffff;
    border: 2px solid #d4af37;
    color: #8b0000;
    font-weight: 900;
    font-size: 14px;
    padding: 6px 14px;
    border-radius: 999px;
    box-shadow: 0 2px 6px rgba(139, 0, 0, 0.08);
}

.match-counter.score-great {
    background: #e8f8ee;
    border-color: #1e8e3e;
    color: #137333;
}

.match-counter.score-try {
    background: #fff3e0;
    border-color: #e65100;
    color: #bf360c;
}

.ctrl-btn {
    background: linear-gradient(180deg, #fff9e6 0%, #ffe6a8 100%);
    border: 2px solid #c99626;
    color: #6b3f00;
    font-weight: 800;
    font-size: 13px;
    padding: 6px 12px;
    border-radius: 10px;
    cursor: pointer;
    transition: transform 0.14s ease, filter 0.14s ease, box-shadow 0.14s ease;
    box-shadow: 0 2px 0 #a37412;
}

.ctrl-btn:hover {
    filter: brightness(1.04);
    transform: translateY(-1px);
}

.ctrl-btn:active {
    transform: translateY(1px);
    box-shadow: 0 1px 0 #a37412;
}

.progress-track {
    width: 100%;
    height: 10px;
    background: rgba(122, 73, 0, 0.12);
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 14px;
}

.progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #ff7a1a 0%, #e6a800 60%, #2eb85c 100%);
    border-radius: 999px;
    transition: width 0.28s cubic-bezier(0.22, 1, 0.36, 1);
}

.drag-hint-toast {
    background: #fff5e0;
    border: 1.5px solid #ff9800;
    color: #7a3b00;
    border-radius: 10px;
    padding: 7px 12px;
    margin-bottom: 12px;
    font-size: 13px;
    font-weight: 800;
    text-align: center;
    display: none;
}

.drag-hint-toast.visible {
    display: block;
    animation: fadeSlideIn 0.2s ease;
}

.arena-grid {
    display: grid;
    grid-template-columns: 1.38fr 0.92fr;
    gap: 18px;
    align-items: start;
}

.column-panel {
    background: rgba(255, 255, 255, 0.78);
    border: 2px solid #e6c677;
    border-radius: 15px;
    padding: 14px;
}

.col-heading {
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 16px;
    font-weight: 900;
    color: #7a4900;
    margin: 0 0 12px 0;
    padding-bottom: 8px;
    border-bottom: 1.5px solid #eed494;
}

.col-badge {
    font-family: 'Trebuchet MS', sans-serif;
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    background: #fff2cc;
    color: #8a5200;
    padding: 3px 9px;
    border-radius: 999px;
    border: 1px solid #d4af37;
}

.slots-list {
    display: flex;
    flex-direction: column;
    gap: 11px;
}

.slot-row {
    background: linear-gradient(90deg, #fffdf8 0%, #fff7e3 100%);
    border: 2px solid #dfc073;
    border-radius: 13px;
    padding: 10px 12px;
    display: grid;
    grid-template-columns: minmax(145px, 0.9fr) auto minmax(180px, 1.2fr);
    align-items: center;
    gap: 10px;
    transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.18s ease, background 0.18s ease;
}

.slot-row.drag-over {
    border-color: #ff6600;
    background: linear-gradient(90deg, #fff4db 0%, #ffe2ad 100%);
    box-shadow: 0 0 0 3px rgba(255, 102, 0, 0.28), 0 6px 14px rgba(204, 82, 0, 0.18);
    transform: scale(1.015);
}

.slot-row.drag-blocked {
    border-color: #c62828 !important;
    background: linear-gradient(90deg, #fff4f4 0%, #ffe3e3 100%) !important;
    box-shadow: 0 0 0 2px rgba(198, 40, 40, 0.22);
}

.slot-row.is-filled {
    border-color: #c78b18;
    background: linear-gradient(90deg, #fffbf0 0%, #fff0c7 100%);
}

.slot-row.missing-shake {
    border-color: #cc0000 !important;
    background: #fff0f0 !important;
    animation: royalShake 0.42s ease;
}

/* --- GRADED GREEN & RED DROP ZONE STATES --- */
.slot-row.result-correct {
    border: 2.5px solid #1e8e3e !important;
    background: linear-gradient(90deg, #f2fcf5 0%, #dcf7e4 100%) !important;
    box-shadow: 0 4px 12px rgba(30, 142, 62, 0.16);
}

.slot-row.result-wrong {
    border: 2.5px solid #d93025 !important;
    background: linear-gradient(90deg, #fff5f5 0%, #fde2e1 100%) !important;
    box-shadow: 0 4px 12px rgba(217, 48, 37, 0.16);
}

.slot-meta {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
}

.slot-num {
    width: 30px;
    height: 30px;
    flex-shrink: 0;
    border-radius: 50%;
    background: linear-gradient(180deg, #e09114 0%, #8a5200 100%);
    color: #ffffff;
    font-weight: 900;
    font-size: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 2px 5px rgba(122, 73, 0, 0.35);
    border: 2px solid #ffe49e;
}

.slot-row.result-correct .slot-num {
    background: linear-gradient(180deg, #34a853 0%, #137333 100%);
    border-color: #b7ebc6;
}

.slot-row.result-wrong .slot-num {
    background: linear-gradient(180deg, #ea4335 0%, #b31412 100%);
    border-color: #f8c6c2;
}

.slot-text {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.slot-label {
    font-size: 14px;
    font-weight: 900;
    color: #5a2500;
    letter-spacing: 0.3px;
    line-height: 1.2;
}

.slot-era {
    font-size: 11px;
    font-weight: 700;
    color: #8a6428;
    margin-top: 2px;
}

.connector {
    font-size: 16px;
    color: #c89d42;
    font-weight: 900;
    transition: color 0.2s ease, transform 0.2s ease;
    text-align: center;
}

.slot-row.is-filled .connector {
    color: #cc5200;
    transform: scale(1.15);
}

.slot-row.result-correct .connector {
    color: #1e8e3e;
}

.slot-row.result-wrong .connector {
    color: #d93025;
}

.drop-socket {
    min-height: 56px;
    border: 2px dashed #d6ae54;
    border-radius: 12px;
    background: rgba(255, 255, 255, 0.82);
    display: flex;
    flex-direction: column;
    align-items: stretch;
    justify-content: center;
    padding: 6px 8px;
    transition: all 0.2s ease;
}

.slot-row.drag-over .drop-socket {
    border: 2.5px dashed #ff6600;
    background: #fff9eb;
    box-shadow: inset 0 0 12px rgba(255, 136, 0, 0.18);
}

.slot-row.is-filled .drop-socket {
    border: 2px solid transparent;
    background: transparent;
    padding: 0;
}

/* Drop Zone itself turns GREEN when correct */
.slot-row.result-correct .drop-socket {
    border: 2.5px solid #1e8e3e;
    background: linear-gradient(135deg, #1e8e3e 0%, #2eb85c 100%);
    padding: 8px 11px;
    box-shadow: 0 4px 12px rgba(30, 142, 62, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.28);
    animation: gradePop 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}

/* Drop Zone itself turns RED when incorrect */
.slot-row.result-wrong .drop-socket {
    border: 2.5px solid #b31412;
    background: linear-gradient(135deg, #c62828 0%, #e53935 100%);
    padding: 8px 11px;
    box-shadow: 0 4px 12px rgba(198, 40, 40, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.25);
    animation: gradePop 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}

.socket-placeholder {
    font-size: 12.5px;
    font-weight: 800;
    color: #9e7a3c;
    text-align: center;
    line-height: 1.3;
    pointer-events: none;
}

.placed-seal {
    width: 100%;
    background: linear-gradient(135deg, #8b1e00 0%, #c44700 55%, #d97a00 100%);
    border: 2px solid #ffd470;
    border-radius: 11px;
    padding: 8px 10px;
    color: #fffdf5;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
    cursor: grab;
    touch-action: none;
    box-shadow: 0 4px 10px rgba(139, 30, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.3);
    animation: snapIn 0.22s cubic-bezier(0.22, 1, 0.36, 1);
}

.placed-seal:active {
    cursor: grabbing;
}

.placed-seal.is-dragging-source {
    opacity: 0.3;
    transform: scale(0.96);
}

.placed-seal-info {
    display: flex;
    align-items: center;
    gap: 8px;
    min-width: 0;
}

.placed-seal-text {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.placed-seal-name {
    font-size: 13.5px;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.2;
}

.placed-seal-meta {
    font-size: 11px;
    font-weight: 700;
    color: #ffe8a8;
    margin-top: 1px;
}

.remove-btn {
    width: 24px;
    height: 24px;
    flex-shrink: 0;
    border-radius: 50%;
    border: 1.5px solid rgba(255, 232, 168, 0.85);
    background: rgba(61, 14, 0, 0.45);
    color: #fff6d6;
    font-weight: 900;
    font-size: 12px;
    cursor: pointer;
    display: flex;
    align-items: center;
    justify-content: center;
    transition: background 0.15s ease, transform 0.15s ease;
}

.remove-btn:hover {
    background: #8b0000;
    transform: scale(1.1);
}

/* Graded content directly inside Green / Red Drop Zone */
.graded-drop-content {
    display: flex;
    flex-direction: column;
    gap: 4px;
    color: #ffffff;
}

.graded-top-row {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}

.graded-name {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 14px;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.2;
}

.graded-pill {
    flex-shrink: 0;
    font-size: 11px;
    font-weight: 900;
    padding: 3px 8px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.22);
    border: 1px solid rgba(255, 255, 255, 0.55);
    color: #ffffff;
    letter-spacing: 0.2px;
}

.graded-correct-hint {
    font-size: 11.5px;
    font-weight: 800;
    color: #fff5f5;
    background: rgba(0, 0, 0, 0.22);
    border-radius: 7px;
    padding: 4px 8px;
    line-height: 1.3;
}

.tray-zone {
    min-height: 270px;
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding: 4px;
    border-radius: 12px;
    transition: background 0.18s ease, box-shadow 0.18s ease;
}

.tray-zone.drag-over {
    background: rgba(255, 179, 71, 0.24);
    box-shadow: inset 0 0 0 2.5px dashed #ff8800;
}

.seal-card {
    background: linear-gradient(135deg, #fffaf0 0%, #ffebbd 100%);
    border: 2.5px solid #c98a1c;
    border-radius: 13px;
    padding: 11px 13px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 10px;
    cursor: grab;
    touch-action: none;
    box-shadow: 0 4px 0 #9b6408, 0 5px 12px rgba(122, 73, 0, 0.16);
    transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease, opacity 0.15s ease;
}

.seal-card:hover {
    transform: translateY(-2px) rotate(-0.4deg);
    border-color: #e65c00;
    box-shadow: 0 6px 0 #9b6408, 0 10px 18px rgba(180, 90, 0, 0.22);
}

.seal-card:active {
    cursor: grabbing;
}

.seal-card.is-dragging-source {
    opacity: 0.3;
    transform: scale(0.96);
}

.seal-left {
    display: flex;
    align-items: center;
    gap: 10px;
    min-width: 0;
}

.wax-emblem {
    width: 34px;
    height: 34px;
    flex-shrink: 0;
    border-radius: 50%;
    background: radial-gradient(circle at 35% 30%, #ff8533, #8b1e00);
    border: 2px solid #ffd470;
    color: #fff6d1;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
    box-shadow: 0 2px 6px rgba(139, 30, 0, 0.32);
}

.seal-info {
    display: flex;
    flex-direction: column;
    min-width: 0;
}

.seal-name {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 15px;
    font-weight: 900;
    color: #4d1f00;
    line-height: 1.25;
}

.seal-meta {
    font-size: 12px;
    font-weight: 700;
    color: #8a5610;
    margin-top: 2px;
}

.drag-grip {
    font-size: 16px;
    font-weight: 900;
    color: #b07d24;
    letter-spacing: -1px;
    flex-shrink: 0;
}

/* Floating dragged ghost card (works smoothly on Mouse + Touch + Shadow DOM) */
.drag-ghost {
    position: absolute;
    pointer-events: none;
    z-index: 9999;
    background: linear-gradient(135deg, #9a2400 0%, #d45200 55%, #e68a00 100%);
    border: 2.5px solid #ffe082;
    border-radius: 13px;
    padding: 10px 13px;
    color: #ffffff;
    display: flex;
    align-items: center;
    gap: 10px;
    box-shadow: 0 16px 32px rgba(90, 25, 0, 0.42), 0 0 0 3px rgba(255, 212, 112, 0.45);
    transform: rotate(-1.5deg) scale(1.04);
    opacity: 0.96;
}

.drag-ghost-name {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 14.5px;
    font-weight: 900;
    color: #ffffff;
    line-height: 1.2;
}

.drag-ghost-meta {
    font-size: 11.5px;
    font-weight: 700;
    color: #ffebb3;
}

.tray-complete {
    background: linear-gradient(180deg, #fffdf0 0%, #ffefc2 100%);
    border: 2.5px dashed #d4af37;
    border-radius: 14px;
    padding: 26px 16px;
    text-align: center;
    color: #7a4900;
    animation: fadeSlideIn 0.25s ease;
}

.tray-complete-icon {
    font-size: 34px;
    margin-bottom: 6px;
}

.tray-complete-title {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 18px;
    font-weight: 900;
    margin-bottom: 4px;
}

.tray-complete-sub {
    font-size: 13px;
    font-weight: 700;
    color: #6b4c22;
}

/* Verdict panel shown on the right after Submit Answers */
.verdict-panel {
    border-radius: 14px;
    padding: 22px 16px;
    text-align: center;
    border: 2.5px solid #d4af37;
    background: linear-gradient(180deg, #fffdf6 0%, #fff3d1 100%);
    animation: fadeSlideIn 0.25s ease;
}

.verdict-panel.perfect {
    border-color: #1e8e3e;
    background: linear-gradient(180deg, #f0fff4 0%, #d8f8e1 100%);
}

.verdict-icon {
    font-size: 40px;
    margin-bottom: 6px;
}

.verdict-score {
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 28px;
    font-weight: 900;
    color: #7a2e00;
    margin: 4px 0;
}

.verdict-panel.perfect .verdict-score {
    color: #137333;
}

.verdict-msg {
    font-size: 13.5px;
    font-weight: 700;
    color: #4a3216;
    margin-bottom: 14px;
    line-height: 1.45;
}

.verdict-legend {
    display: flex;
    flex-direction: column;
    gap: 8px;
    text-align: left;
    background: rgba(255, 255, 255, 0.78);
    border-radius: 10px;
    padding: 10px 12px;
    border: 1.5px solid rgba(122, 73, 0, 0.16);
    font-size: 13px;
    font-weight: 800;
}

.legend-item {
    display: flex;
    align-items: center;
    gap: 8px;
}

.legend-dot {
    width: 16px;
    height: 16px;
    border-radius: 5px;
    flex-shrink: 0;
}

.legend-dot.green {
    background: #1e8e3e;
}

.legend-dot.red {
    background: #d93025;
}

.alert-banner {
    margin-top: 14px;
    padding: 10px 14px;
    border-radius: 10px;
    background: #fff0f0;
    border: 2px solid #cc0000;
    color: #990000;
    font-size: 13.5px;
    font-weight: 800;
    display: none;
}

.alert-banner.visible {
    display: block;
    animation: fadeSlideIn 0.2s ease;
}

.submit-row {
    margin-top: 16px;
    display: flex;
    justify-content: center;
}

.submit-royal-btn {
    width: 100%;
    padding: 13px 20px;
    border-radius: 13px;
    border: 2px solid #993300;
    background: linear-gradient(180deg, #ff7a1a 0%, #d94800 100%);
    color: #ffffff;
    font-family: 'Trebuchet MS', 'Segoe UI', sans-serif;
    font-size: 17px;
    font-weight: 900;
    letter-spacing: 0.4px;
    cursor: pointer;
    box-shadow: 0 4px 0 #7a2600, 0 8px 16px rgba(153, 51, 0, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.35);
    transition: transform 0.14s ease, filter 0.14s ease, box-shadow 0.14s ease;
}

.submit-royal-btn:hover {
    filter: brightness(1.06);
    transform: translateY(-2px);
}

.submit-royal-btn:active {
    transform: translateY(2px);
    box-shadow: 0 2px 0 #7a2600;
}

.submit-royal-btn.ready-glow {
    background: linear-gradient(180deg, #2eb85c 0%, #007a29 100%);
    border-color: #005c1f;
    box-shadow: 0 4px 0 #004718, 0 8px 20px rgba(0, 122, 41, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.38);
}

@keyframes snapIn {
    0% { transform: scale(0.88); opacity: 0.55; }
    70% { transform: scale(1.03); opacity: 1; }
    100% { transform: scale(1); opacity: 1; }
}

@keyframes gradePop {
    0% { transform: scale(0.95); }
    60% { transform: scale(1.025); }
    100% { transform: scale(1); }
}

@keyframes fadeSlideIn {
    from { opacity: 0; transform: translateY(-4px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes royalShake {
    0%, 100% { transform: translateX(0); }
    20% { transform: translateX(-6px); }
    40% { transform: translateX(6px); }
    60% { transform: translateX(-4px); }
    80% { transform: translateX(4px); }
}

@media (max-width: 820px) {
    .arena-grid {
        grid-template-columns: 1fr;
    }
    .slot-row {
        grid-template-columns: 1fr;
        gap: 6px;
    }
    .connector {
        display: none;
    }
    .tray-zone {
        min-height: 120px;
    }
}
"""

LINEAGE_DND_JS = """
export default function ({ parentElement, data, setTriggerValue }) {
    const root = parentElement.querySelector("#royal-match-root");
    if (!root || !data) return;

    const slots = Array.isArray(data.slots) ? data.slots : [];
    const cards = Array.isArray(data.cards) ? data.cards : [];
    const cardMap = {};
    cards.forEach((c) => { cardMap[c.id] = c; });

    const attemptId = data.attempt_id || 0;
    const incomingSubmitted = Boolean(data.submitted);
    const incomingMatches = (data.initial_matches && typeof data.initial_matches === "object")
        ? { ...data.initial_matches }
        : {};

    // CRITICAL FIX: Once initialized for this attempt, the browser DOM state (root._matches)
    // is the single source of truth during play so Streamlit reruns can NEVER pull dropped
    // seals back to the Royal Name Seals tray!
    if (root._initialized && root._attemptId === attemptId) {
        if (incomingSubmitted && !root._submitted) {
            root._submitted = true;
            if (Object.keys(root._matches).length === 0 && Object.keys(incomingMatches).length > 0) {
                root._matches = { ...incomingMatches };
            }
            if (typeof root._render === "function") {
                root._render();
            }
        }
        return () => {
            if (!root.isConnected && typeof root._cleanupDrag === "function") {
                root._cleanupDrag();
            }
        };
    }

    // Fresh mount or brand-new attempt
    if (typeof root._cleanupDrag === "function") {
        root._cleanupDrag();
    }

    root._attemptId = attemptId;
    root._submitted = incomingSubmitted;
    root._matches = { ...incomingMatches };
    root._activeDrag = null;
    root._missingSlotIds = [];
    root._alertMessage = "";
    root._hintToast = "";

    const defaultOrder = Array.isArray(data.card_order) && data.card_order.length === cards.length
        ? [...data.card_order]
        : cards.map((c) => c.id);
    root._cardOrder = defaultOrder;
    root._initialized = true;

    // Prevent native HTML5 drag-ghost from hijacking pointer drag
    if (!root._dragPreventBound) {
        root.addEventListener("dragstart", (ev) => ev.preventDefault());
        root._dragPreventBound = true;
    }

    function escapeHtml(str) {
        return String(str || "")
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function getPlacedCardIds() {
        return new Set(Object.values(root._matches));
    }

    function findSlotByCard(cardId) {
        for (const [slotId, cid] of Object.entries(root._matches)) {
            if (cid === cardId) return slotId;
        }
        return null;
    }

    function placeCardInSlot(cardId, targetSlotId, fromSlotId) {
        if (root._submitted || !cardMap[cardId]) return;
        const sourceSlot = fromSlotId || findSlotByCard(cardId);
        const existingInTarget = root._matches[targetSlotId];

        if (sourceSlot === targetSlotId) {
            render();
            return;
        }

        // Never silently push an already-dropped seal back to the tray!
        // Dropping from the tray requires an empty Drop Zone; dragging between two
        // Drop Zones cleanly swaps them without sending either back to the tray.
        if (existingInTarget && !sourceSlot) {
            root._hintToast = "🔒 That Drop Zone already has a seal! Drop into an empty Drop Zone, or remove the existing seal with ✕ first.";
            render();
            return;
        }

        if (sourceSlot) {
            delete root._matches[sourceSlot];
        }

        if (existingInTarget && sourceSlot) {
            root._matches[sourceSlot] = existingInTarget;
        }

        root._matches[targetSlotId] = cardId;
        root._missingSlotIds = [];
        root._alertMessage = "";
        root._hintToast = "";
        render();
    }

    function removeCardFromSlot(slotId) {
        if (root._submitted) return;
        if (root._matches[slotId]) {
            delete root._matches[slotId];
            root._missingSlotIds = [];
            root._alertMessage = "";
            root._hintToast = "";
            render();
        }
    }

    function shuffleUnplaced() {
        if (root._submitted) return;
        const arr = [...root._cardOrder];
        for (let i = arr.length - 1; i > 0; i--) {
            const j = Math.floor(Math.random() * (i + 1));
            const tmp = arr[i];
            arr[i] = arr[j];
            arr[j] = tmp;
        }
        root._cardOrder = arr;
        root._hintToast = "";
        render();
    }

    function clearAllMatches() {
        if (root._submitted) return;
        if (Object.keys(root._matches).length === 0) return;
        root._matches = {};
        root._missingSlotIds = [];
        root._alertMessage = "";
        root._hintToast = "";
        render();
    }

    function handleSubmit() {
        if (root._submitted) return;
        const missing = slots.filter((s) => !root._matches[s.id]);
        if (missing.length > 0) {
            root._missingSlotIds = missing.map((s) => s.id);
            const labels = missing.map((s) => `#${s.num} (${s.slot_title})`).join(", ");
            root._alertMessage = `⚠️ Please pick and drop a Royal Seal into all ${slots.length} Drop Zones before submitting! Still empty: ${labels}`;
            render();
            return;
        }
        root._missingSlotIds = [];
        root._alertMessage = "";
        root._hintToast = "";
        root._submitted = true;
        const finalMatches = { ...root._matches };
        render();
        // Single atomic trigger to Python ONLY on Submit Answers (zero mid-drag reruns!)
        setTriggerValue("submitted", finalMatches);
    }

    function findDropSlot(clientX, clientY, ghostRect) {
        const slotEls = Array.from(root.querySelectorAll(".slot-row"));

        // 1. Exact pointer hit inside a Drop Zone row
        for (const el of slotEls) {
            const rect = el.getBoundingClientRect();
            if (
                clientX >= rect.left &&
                clientX <= rect.right &&
                clientY >= rect.top &&
                clientY <= rect.bottom
            ) {
                return el;
            }
        }

        // 2. Forgiving fallback: largest overlap with the dragged seal card
        if (ghostRect) {
            let bestEl = null;
            let bestArea = 0;
            for (const el of slotEls) {
                const rect = el.getBoundingClientRect();
                const ox = Math.max(0, Math.min(ghostRect.right, rect.right) - Math.max(ghostRect.left, rect.left));
                const oy = Math.max(0, Math.min(ghostRect.bottom, rect.bottom) - Math.max(ghostRect.top, rect.top));
                const area = ox * oy;
                if (area > bestArea && oy >= rect.height * 0.25 && ox >= 24) {
                    bestArea = area;
                    bestEl = el;
                }
            }
            if (bestEl) return bestEl;
        }

        return null;
    }

    function isPointOverTray(clientX, clientY) {
        const trayEl = root.querySelector("#royal-tray");
        if (!trayEl) return false;
        const rect = trayEl.getBoundingClientRect();
        return (
            clientX >= rect.left &&
            clientX <= rect.right &&
            clientY >= rect.top &&
            clientY <= rect.bottom
        );
    }

    function startPointerDrag(e, cardId, fromSlotId, sourceEl) {
        if (root._submitted) return;
        if (e.button !== undefined && e.button !== 0) return;
        if (e.target && e.target.closest && e.target.closest("[data-remove-slot]")) return;

        const card = cardMap[cardId];
        if (!card) return;

        e.preventDefault();

        const startX = e.clientX;
        const startY = e.clientY;
        const sourceRect = sourceEl.getBoundingClientRect();
        const offsetX = startX - sourceRect.left;
        const offsetY = startY - sourceRect.top;

        let movedEnough = false;
        let ghostEl = null;
        let hoveredSlotEl = null;

        function createGhost(clientX, clientY) {
            const rootRect = root.getBoundingClientRect();
            ghostEl = document.createElement("div");
            ghostEl.className = "drag-ghost";
            ghostEl.style.width = `${Math.max(190, sourceRect.width)}px`;
            ghostEl.innerHTML = `
                <div class="wax-emblem" style="width:30px;height:30px;font-size:14px;">🔱</div>
                <div style="display:flex;flex-direction:column;min-width:0;">
                    <span class="drag-ghost-name">${escapeHtml(card.name)}</span>
                    <span class="drag-ghost-meta">${escapeHtml(card.meta)}</span>
                </div>
            `;
            ghostEl.style.left = `${clientX - rootRect.left - offsetX}px`;
            ghostEl.style.top = `${clientY - rootRect.top - offsetY}px`;
            root.appendChild(ghostEl);
            sourceEl.classList.add("is-dragging-source");
        }

        function clearHoverClasses() {
            root.querySelectorAll(".drag-over").forEach((n) => n.classList.remove("drag-over"));
            root.querySelectorAll(".drag-blocked").forEach((n) => n.classList.remove("drag-blocked"));
        }

        function updateHoverHighlights(clientX, clientY) {
            const ghostRect = ghostEl ? ghostEl.getBoundingClientRect() : null;
            const slotEl = findDropSlot(clientX, clientY, ghostRect);

            if (hoveredSlotEl && hoveredSlotEl !== slotEl) {
                hoveredSlotEl.classList.remove("drag-over");
                hoveredSlotEl.classList.remove("drag-blocked");
            }
            hoveredSlotEl = slotEl;

            if (hoveredSlotEl) {
                const targetId = hoveredSlotEl.getAttribute("data-slot-id");
                const targetOccupied = Boolean(root._matches[targetId]);
                if (!fromSlotId && targetOccupied) {
                    hoveredSlotEl.classList.remove("drag-over");
                    hoveredSlotEl.classList.add("drag-blocked");
                } else {
                    hoveredSlotEl.classList.remove("drag-blocked");
                    hoveredSlotEl.classList.add("drag-over");
                }
            }

            const trayEl = root.querySelector("#royal-tray");
            if (trayEl) {
                if (fromSlotId && !slotEl && isPointOverTray(clientX, clientY)) {
                    trayEl.classList.add("drag-over");
                } else {
                    trayEl.classList.remove("drag-over");
                }
            }
        }

        function cleanup() {
            window.removeEventListener("pointermove", onPointerMove);
            window.removeEventListener("pointerup", onPointerUp);
            window.removeEventListener("pointercancel", onPointerCancel);
            if (ghostEl && ghostEl.parentNode) {
                ghostEl.parentNode.removeChild(ghostEl);
            }
            sourceEl.classList.remove("is-dragging-source");
            clearHoverClasses();
            root._activeDrag = null;
            root._cleanupDrag = null;
        }

        function onPointerMove(moveEvent) {
            const dx = moveEvent.clientX - startX;
            const dy = moveEvent.clientY - startY;
            if (!movedEnough && Math.hypot(dx, dy) >= 5) {
                movedEnough = true;
                createGhost(moveEvent.clientX, moveEvent.clientY);
            }
            if (movedEnough && ghostEl) {
                moveEvent.preventDefault();
                const rootRect = root.getBoundingClientRect();
                ghostEl.style.left = `${moveEvent.clientX - rootRect.left - offsetX}px`;
                ghostEl.style.top = `${moveEvent.clientY - rootRect.top - offsetY}px`;
                updateHoverHighlights(moveEvent.clientX, moveEvent.clientY);
            }
        }

        function onPointerUp(upEvent) {
            const wasDragging = movedEnough;
            const ghostRect = (wasDragging && ghostEl) ? ghostEl.getBoundingClientRect() : null;
            const dropSlotEl = wasDragging ? findDropSlot(upEvent.clientX, upEvent.clientY, ghostRect) : null;
            const dropSlotId = dropSlotEl ? dropSlotEl.getAttribute("data-slot-id") : null;
            const droppedOverTray = wasDragging && fromSlotId && !dropSlotId && isPointOverTray(upEvent.clientX, upEvent.clientY);
            cleanup();

            if (!wasDragging) {
                // Pure Pick-and-Drop only: a quick click without dragging does not place or remove a seal
                if (!fromSlotId) {
                    root._hintToast = "✋ Pick up (hold) a Royal Name Seal and drag-drop it directly into an empty Drop Zone box!";
                    render();
                }
                return;
            }

            if (dropSlotId) {
                placeCardInSlot(cardId, dropSlotId, fromSlotId);
            } else if (droppedOverTray) {
                // ONLY return a placed seal to the tray when explicitly dropped back on the Royal Name Seals tray!
                removeCardFromSlot(fromSlotId);
            }
            // If released in dead space (outside any Drop Zone and outside the tray),
            // do NOTHING — the seal stays firmly locked where it was!
        }

        function onPointerCancel() {
            cleanup();
        }

        root._activeDrag = { cardId, fromSlotId };
        root._cleanupDrag = cleanup;
        window.addEventListener("pointermove", onPointerMove, { passive: false });
        window.addEventListener("pointerup", onPointerUp);
        window.addEventListener("pointercancel", onPointerCancel);
    }

    function render() {
        const placedIds = getPlacedCardIds();
        const matchedCount = Object.keys(root._matches).length;
        const totalCount = slots.length;
        const pct = totalCount ? Math.round((matchedCount / totalCount) * 100) : 0;
        const allMatched = matchedCount === totalCount && totalCount > 0;
        const isSubmitted = root._submitted;

        const correctCount = isSubmitted
            ? slots.reduce((acc, s) => acc + (root._matches[s.id] === s.id ? 1 : 0), 0)
            : 0;

        const unplacedIds = root._cardOrder.filter((cid) => !placedIds.has(cid) && cardMap[cid]);

        let slotsHtml = "";
        slots.forEach((slot) => {
            const placedCardId = root._matches[slot.id];
            const placedCard = placedCardId ? cardMap[placedCardId] : null;
            const isMissing = root._missingSlotIds.includes(slot.id);
            const isCorrect = isSubmitted && placedCardId === slot.id;
            const isWrong = isSubmitted && placedCardId !== slot.id;

            const rowClasses = [
                "slot-row",
                !isSubmitted && placedCard ? "is-filled" : "",
                !isSubmitted && isMissing ? "missing-shake" : "",
                isCorrect ? "result-correct" : "",
                isWrong ? "result-wrong" : "",
            ].filter(Boolean).join(" ");

            let socketInner = "";
            if (isSubmitted) {
                const displayName = placedCard ? placedCard.name : "Not Placed";
                const statusBadge = isCorrect ? "✅ Correct" : "❌ Incorrect";
                const correctionLine = isWrong
                    ? `<div class="graded-correct-hint">✔ Correct Answer: <strong>${escapeHtml(slot.correct_name)}</strong></div>`
                    : "";
                socketInner = `
                    <div class="graded-drop-content">
                        <div class="graded-top-row">
                            <span class="graded-name">${escapeHtml(displayName)}</span>
                            <span class="graded-pill">${statusBadge}</span>
                        </div>
                        ${correctionLine}
                    </div>
                `;
            } else if (placedCard) {
                socketInner = `
                    <div class="placed-seal"
                         draggable="false"
                         data-card-id="${escapeHtml(placedCard.id)}"
                         data-from-slot="${escapeHtml(slot.id)}"
                         title="Drag to swap with another Drop Zone, drag back to Royal Name Seals tray, or click ✕">
                        <div class="placed-seal-info">
                            <span style="font-size:15px;">🔱</span>
                            <div class="placed-seal-text">
                                <span class="placed-seal-name">${escapeHtml(placedCard.name)}</span>
                                <span class="placed-seal-meta">${escapeHtml(placedCard.meta)}</span>
                            </div>
                        </div>
                        <button type="button"
                                class="remove-btn"
                                data-remove-slot="${escapeHtml(slot.id)}"
                                title="Return seal to tray">✕</button>
                    </div>
                `;
            } else {
                socketInner = `<div class="socket-placeholder">⬇️ Drop Royal Name Here</div>`;
            }

            const connectorIcon = isSubmitted
                ? (isCorrect ? "✅" : "❌")
                : (placedCard ? "🔗" : "➔");

            slotsHtml += `
                <div class="${rowClasses}" data-slot-id="${escapeHtml(slot.id)}">
                    <div class="slot-meta">
                        <div class="slot-num">${slot.num}</div>
                        <div class="slot-text">
                            <div class="slot-label">${escapeHtml(slot.slot_title)}</div>
                            <div class="slot-era">${escapeHtml(slot.era_tag)}</div>
                        </div>
                    </div>
                    <div class="connector">${connectorIcon}</div>
                    <div class="drop-socket">${socketInner}</div>
                </div>
            `;
        });

        let rightColHeading = isSubmitted ? "🏆 Royal Result" : "🪙 Royal Name Seals";
        let rightColBadge = isSubmitted ? `${correctCount} / ${totalCount} Correct` : `${unplacedIds.length} Remaining`;
        let trayHtml = "";

        if (isSubmitted) {
            const isPerfect = correctCount === totalCount;
            const verdictIcon = isPerfect ? "👑" : (correctCount >= 4 ? "🎉" : "📜");
            const verdictMsg = isPerfect
                ? "Glorious Mastery! Every single Drop Zone turned Green!"
                : (correctCount >= 4
                    ? "Awesome work, Warrior! Review any Red Drop Zone on the left to master the full lineage."
                    : "Check the Green & Red Drop Zones on the left to learn the verified pairs, then try again!");
            trayHtml = `
                <div class="verdict-panel ${isPerfect ? "perfect" : ""}">
                    <div class="verdict-icon">${verdictIcon}</div>
                    <div class="verdict-score">${correctCount} / ${totalCount} Matched</div>
                    <div class="verdict-msg">${verdictMsg}</div>
                    <div class="verdict-legend">
                        <div class="legend-item">
                            <span class="legend-dot green"></span>
                            <span>Green Drop Zone = Correct Match</span>
                        </div>
                        <div class="legend-item">
                            <span class="legend-dot red"></span>
                            <span>Red Drop Zone = Incorrect (shows right answer)</span>
                        </div>
                    </div>
                </div>
            `;
        } else if (unplacedIds.length === 0) {
            trayHtml = `
                <div class="tray-complete">
                    <div class="tray-complete-icon">🛡️</div>
                    <div class="tray-complete-title">All ${totalCount} Drop Zones Filled!</div>
                    <div class="tray-complete-sub">Drag any placed seal to swap positions (or drop it here / click ✕ to move it back), then click <strong>Submit Answers</strong> below!</div>
                </div>
            `;
        } else {
            unplacedIds.forEach((cid) => {
                const card = cardMap[cid];
                trayHtml += `
                    <div class="seal-card"
                         draggable="false"
                         data-card-id="${escapeHtml(card.id)}"
                         title="Pick up and drop directly into an empty Drop Zone on the left">
                        <div class="seal-left">
                            <div class="wax-emblem">🔱</div>
                            <div class="seal-info">
                                <div class="seal-name">${escapeHtml(card.name)}</div>
                                <div class="seal-meta">${escapeHtml(card.meta)}</div>
                            </div>
                        </div>
                        <div class="drag-grip">⋮⋮</div>
                    </div>
                `;
            });
        }

        const counterClass = isSubmitted
            ? (correctCount >= 4 ? "match-counter score-great" : "match-counter score-try")
            : "match-counter";
        const counterText = isSubmitted
            ? `Score: ${correctCount} / ${totalCount}`
            : `Placed: ${matchedCount} / ${totalCount}`;

        const controlsHtml = isSubmitted
            ? `<span class="${counterClass}">${counterText}</span>`
            : `
                <span class="${counterClass}">${counterText}</span>
                <button type="button" class="ctrl-btn" id="btn-shuffle">🔀 Shuffle Seals</button>
                <button type="button" class="ctrl-btn" id="btn-clear">↩️ Clear All</button>
            `;

        const tipText = isSubmitted
            ? "Green Drop Zones are correct matches; Red Drop Zones show the correct Royal Family member."
            : "Pick up a Royal Name Seal and drop it directly into its matching Drop Zone — no Enter key needed!";

        const submitSectionHtml = isSubmitted
            ? ""
            : `
                <div class="alert-banner ${root._alertMessage ? "visible" : ""}">
                    ${escapeHtml(root._alertMessage)}
                </div>
                <div class="submit-row">
                    <button type="button"
                            class="submit-royal-btn ${allMatched ? "ready-glow" : ""}"
                            id="btn-submit-lineage">
                        ${allMatched ? "✅ Submit Answers" : `✅ Submit Answers (${matchedCount}/${totalCount} Placed)`}
                    </button>
                </div>
            `;

        root.innerHTML = `
            <div class="arena-shell">
                <div class="arena-header">
                    <div class="arena-title-wrap">
                        <div class="arena-title">🏰 Royal Bhosale Match-the-Pair Board</div>
                        <div class="arena-tip">${tipText}</div>
                    </div>
                    <div class="arena-controls">
                        ${controlsHtml}
                    </div>
                </div>

                <div class="progress-track">
                    <div class="progress-fill" style="width: ${isSubmitted ? Math.round((correctCount / totalCount) * 100) : pct}%;"></div>
                </div>

                <div class="drag-hint-toast ${root._hintToast ? "visible" : ""}">
                    ${escapeHtml(root._hintToast)}
                </div>

                <div class="arena-grid">
                    <div class="column-panel">
                        <div class="col-heading">
                            <span>🌳 Family Tree Crests</span>
                            <span class="col-badge">${isSubmitted ? "Graded Drop Zones" : "Drop Zones"}</span>
                        </div>
                        <div class="slots-list">
                            ${slotsHtml}
                        </div>
                    </div>

                    <div class="column-panel">
                        <div class="col-heading">
                            <span>${rightColHeading}</span>
                            <span class="col-badge">${rightColBadge}</span>
                        </div>
                        <div class="tray-zone" id="royal-tray">
                            ${trayHtml}
                        </div>
                    </div>
                </div>

                ${submitSectionHtml}
            </div>
        `;

        bindEvents();
    }

    function bindEvents() {
        if (root._submitted) return;

        const shuffleBtn = root.querySelector("#btn-shuffle");
        if (shuffleBtn) shuffleBtn.onclick = shuffleUnplaced;

        const clearBtn = root.querySelector("#btn-clear");
        if (clearBtn) clearBtn.onclick = clearAllMatches;

        const submitBtn = root.querySelector("#btn-submit-lineage");
        if (submitBtn) submitBtn.onclick = handleSubmit;

        // Explicit remove button inside placed seals
        root.querySelectorAll("[data-remove-slot]").forEach((btn) => {
            btn.addEventListener("pointerdown", (e) => e.stopPropagation());
            btn.onclick = (e) => {
                e.stopPropagation();
                removeCardFromSlot(btn.getAttribute("data-remove-slot"));
            };
        });

        // Pure Pointer Pick-and-Drop on tray seals
        root.querySelectorAll(".seal-card").forEach((el) => {
            const cardId = el.getAttribute("data-card-id");
            el.addEventListener("pointerdown", (e) => {
                startPointerDrag(e, cardId, null, el);
            });
        });

        // Pure Pointer Pick-and-Drop on already placed seals (swap or explicitly drag back to tray)
        root.querySelectorAll(".placed-seal").forEach((el) => {
            const cardId = el.getAttribute("data-card-id");
            const fromSlotId = el.getAttribute("data-from-slot");
            el.addEventListener("pointerdown", (e) => {
                startPointerDrag(e, cardId, fromSlotId, el);
            });
        });
    }

    root._render = render;
    render();

    return () => {
        if (!root.isConnected && typeof root._cleanupDrag === "function") {
            root._cleanupDrag();
        }
    };
}
"""


def _has_components_v2():
    return (
        hasattr(st, "components")
        and hasattr(st.components, "v2")
        and hasattr(st.components.v2, "component")
    )


@st.cache_resource
def _get_lineage_dnd_component():
    if _has_components_v2():
        return st.components.v2.component(
            "swarajya_royal_lineage_match_v4",
            html=LINEAGE_DND_HTML,
            css=LINEAGE_DND_CSS,
            js=LINEAGE_DND_JS,
            isolate_styles=True,
        )
    return None


def _extract_v2_field(result, field_name, default=None):
    if result is None:
        return default
    if hasattr(result, field_name):
        val = getattr(result, field_name)
        return default if val is None else val
    if isinstance(result, dict):
        val = result.get(field_name)
        return default if val is None else val
    try:
        val = result[field_name]
        return default if val is None else val
    except Exception:
        return default


def _ensure_lineage_card_order():
    blanks = questions["Lineage"][0]["blanks"]
    valid_ids = [b["id"] for b in blanks]
    order = st.session_state.get("lineage_card_order")
    if not order or set(order) != set(valid_ids):
        shuffled = list(valid_ids)
        random.shuffle(shuffled)
        # Avoid matching the exact identity order so the puzzle always feels shuffled
        if shuffled == valid_ids and len(shuffled) > 1:
            shuffled.append(shuffled.pop(0))
        st.session_state.lineage_card_order = shuffled
    return st.session_state.lineage_card_order


# --- INTERACTIVE TIMELINE MILESTONES ---
TIMELINE_EVENTS = [
    {
        "year": "1630",
        "title": "Birth of Chhatrapati Shivaji Maharaj",
        "icon": "🦁",
        "place": "Shivneri Fort, Junnar (19 Feb 1630)",
        "summary": "On February 19, 1630, Shivaji Maharaj was born to Shahaji Raje and Rajmata Jijabai atop Shivneri Fort. Named after Goddess Shivai, he grew up hearing tales of bravery, dharma, and self-rule.",
        "lesson": "Great visions begin with strong values nurtured at home.",
    },
    {
        "year": "1640",
        "title": "Maharaj's First Wedding (with Maharani Saibai)",
        "icon": "💐",
        "place": "Lal Mahal, Pune (14 May 1640)",
        "summary": "At Lal Mahal in Pune, young Shivaji Maharaj married Maharani Saibai of the royal Nimbalkar family of Phaltan. Wise, dignified, and deeply supportive, she became his chief queen and trusted confidante.",
        "lesson": "Strong partnerships built on trust and respect strengthen great missions.",
    },
    {
        "year": "1645",
        "title": "Oath of Raireshwar",
        "icon": "🔥",
        "place": "Raireshwar Temple, Bhor (April 1645)",
        "summary": "At just 15, young Shivaji gathered his loyal Mavala companions inside the Raireshwar temple and took a sacred lifelong oath to establish Hindavi Swarajya—a just kingdom ruled for the welfare of its people.",
        "lesson": "A fearless purpose unites ordinary people to achieve extraordinary things.",
    },
    {
        "year": "1646",
        "title": "Capture of Torna (Prachandagad)",
        "icon": "⛰️",
        "place": "Torna Fort, Pune (1646)",
        "summary": "At age 16, Shivaji Maharaj captured Torna—the very first fort of Swarajya—and renamed it Prachandagad. Hidden treasure discovered during repairs funded the construction of the majestic Rajgad Fort nearby.",
        "lesson": "Strategy and timing can win victories greater than brute strength alone.",
    },
    {
        "year": "1648",
        "title": "Fateh Khan Incident (Battle of Purandar)",
        "icon": "🛡️",
        "place": "Purandar & Shirwal, Pune (Aug 1648)",
        "summary": "When Adil Shah sent General Fateh Khan with a large army to crush young Swarajya, 18-year-old Shivaji Maharaj defended Purandar Fort with brilliant guerrilla tactics, recaptured Subhanmangal, and routed Fateh Khan's forces.",
        "lesson": "Knowing your terrain and acting decisively can overcome a much larger force.",
    },
    {
        "year": "1657",
        "title": "Birth of Chhatrapati Sambhaji Maharaj",
        "icon": "👶",
        "place": "Purandar Fort, Pune (14 May 1657)",
        "summary": "Chhatrapati Sambhaji Maharaj, the eldest son of Shivaji Maharaj and Maharani Saibai, was born at Purandar Fort. Raised under Rajmata Jijabai's care, he grew into a fearless warrior and accomplished Sanskrit scholar.",
        "lesson": "Raising the next generation with courage and wisdom protects a legacy.",
    },
    {
        "year": "1659",
        "title": "Afzal Khan Vadh (Battle of Pratapgad)",
        "icon": "⚔️",
        "place": "Pratapgad Fort, Satara (10 Nov 1659)",
        "summary": "Facing the massive Adil Shahi army led by Afzal Khan, Shivaji Maharaj anticipated treachery during their meeting at Pratapgad, defeated Afzal Khan with his Wagh Nakh, and swiftly captured enemy forts across the region.",
        "lesson": "Stay calm under pressure, prepare for the unexpected, and plan two steps ahead.",
    },
    {
        "year": "1660",
        "title": "Battle of Pawankhind",
        "icon": "🗡️",
        "place": "Ghodkhind (Pawankhind), Kolhapur (13 July 1660)",
        "summary": "Breaking out of Siddi Jauhar's siege of Panhala in pouring rain, Shivaji Maharaj marched toward Vishalgad while Baji Prabhu Deshpande and 300 brave Mavalas held off thousands of pursuers in the narrow pass until cannon fire signaled Maharaj's safe arrival.",
        "lesson": "True devotion to duty turns a narrow mountain pass into eternal glory.",
    },
    {
        "year": "1663",
        "title": "Surgical Strike on Shaista Khan at Lal Mahal",
        "icon": "🌙",
        "place": "Lal Mahal, Pune (5 April 1663)",
        "summary": "With Mughal general Shaista Khan occupying Pune's Lal Mahal alongside a vast army, Shivaji Maharaj led a daring covert night raid into his own childhood home—severing three of Shaista Khan's fingers as the terrified general escaped through a window and fled Pune.",
        "lesson": "Boldness, stealth, and intimate knowledge of home ground can stun a mighty opponent.",
    },
    {
        "year": "Jan 1664",
        "title": "Surat chi Loot (First Sack of Surat)",
        "icon": "💰",
        "place": "Surat, Gujarat (5–8 Jan 1664)",
        "summary": "To recover the heavy losses inflicted by Mughal raids on Swarajya, Shivaji Maharaj marched swiftly with 4,000 cavalry to Surat—the richest Mughal port—and seized vast treasury wealth to strengthen Maratha forts and armies while sparing ordinary citizens and places of worship.",
        "lesson": "Striking an adversary's economic strength can shift the balance of power.",
    },
    {
        "year": "23 Jan 1664",
        "title": "Passing of Shahaji Maharaj",
        "icon": "🕯️",
        "place": "Hodigere, Karnataka (23 Jan 1664)",
        "summary": "Shahaji Raje Bhosale—visionary father of Shivaji Maharaj and a legendary general in his own right—passed away following a hunting accident near Hodigere. His dream of self-rule lived on through Swarajya.",
        "lesson": "Honoring our elders means carrying their highest ideals forward.",
    },
    {
        "year": "1665",
        "title": "Treaty of Purandar",
        "icon": "📜",
        "place": "Purandar Fort, Pune (11 June 1665)",
        "summary": "Surrounded by Mirza Raja Jai Singh's massive Mughal army and seeking to protect his people and soldiers from devastation, Shivaji Maharaj signed a strategic peace treaty—temporarily ceding 23 forts to preserve Swarajya's core strength for future recovery.",
        "lesson": "Knowing when to step back tactically preserves the strength to win the long game.",
    },
    {
        "year": "1666",
        "title": "Agra Varun Sutka (Escape from Agra)",
        "icon": "🧺",
        "place": "Agra to Raigad (17 Aug 1666)",
        "summary": "Placed under strict house arrest by Aurangzeb after standing up fearlessly in the Mughal court, Shivaji Maharaj outwitted imperial guards using giant sweet baskets and journeyed safely across hundreds of miles back to Rajgad.",
        "lesson": "Sharp presence of mind can open doors even inside the tightest prison.",
    },
    {
        "year": "1670",
        "title": "Capture of Sinhgad (Kondhana)",
        "icon": "🧗",
        "place": "Sinhgad Fort, Pune (4 Feb 1670)",
        "summary": "Launching the campaign to reclaim forts lost under the Treaty of Purandar, Subhedar Tanaji Malusare scaled the sheer cliffs of Kondhana at night and won back the fort with supreme sacrifice—inspiring Maharaj's famous words: 'Gad aala, pan sinha gela!'",
        "lesson": "Courageous teamwork and sacrifice achieve what seems impossible.",
    },
    {
        "year": "1674",
        "title": "Rajyabhishek (Royal Coronation)",
        "icon": "👑",
        "place": "Raigad Fort, Maharashtra (6 June 1674)",
        "summary": "On June 6, 1674, Shivaji Maharaj was crowned Chhatrapati at Raigad Fort, formally inaugurating a sovereign Hindavi Swarajya with an Ashtapradhan council of eight ministers, fair justice, and a powerful navy.",
        "lesson": "True sovereignty is built on institutions, justice, and service to every citizen.",
    },
]


# --- WARRIOR RANK & PROGRESS HELPERS ---
def get_progress_stats():
    total_lineage = len(questions["Lineage"][0]["blanks"])
    total_early_years = len(questions["Early_Years"])
    total_weapons = len(questions["Weapons"])
    total_torna = len(questions["Torna"])

    earned_quiz = (
        st.session_state.scores.get("Lineage", 0)
        + st.session_state.scores.get("Early_Years", 0)
        + st.session_state.scores.get("Weapons", 0)
        + st.session_state.scores.get("Torna", 0)
    )
    possible_quiz = total_lineage + total_early_years + total_weapons + total_torna
    oath_done = 1 if st.session_state.get("Oath_submitted") else 0

    earned_total = earned_quiz + oath_done
    possible_total = possible_quiz + 1
    pct = int(round((earned_total / possible_total) * 100)) if possible_total else 0

    if pct >= 90 and oath_done:
        rank = ("👑 Sarnobat of Swarajya", "Supreme Champion of the Maratha Realm", "#b8860b", "#fff8dc")
    elif pct >= 70:
        rank = ("🏰 Killedar", "Master Guardian of Swarajya Forts", "#6600cc", "#f2e6ff")
    elif pct >= 45:
        rank = ("🐎 Sardar", "Valiant Commander of the Sahyadris", "#0066cc", "#e6f2ff")
    elif pct >= 20:
        rank = ("🗡️ Shiledar", "Brave Cavalry Warrior of Swarajya", "#00802b", "#e6ffe6")
    else:
        rank = ("🚩 शूर Mavla", "Rising Hero of the Sahyadri Valleys", "#cc5200", "#ffeedc")

    chapters_done = sum(
        1 for ch in ("Lineage", "Weapons", "Torna", "Early_Years", "Oath") if st.session_state.get(f"{ch}_submitted")
    )

    return {
        "earned_quiz": earned_quiz,
        "possible_quiz": possible_quiz,
        "earned_total": earned_total,
        "possible_total": possible_total,
        "pct": pct,
        "oath_done": bool(oath_done),
        "chapters_done": chapters_done,
        "rank_title": rank[0],
        "rank_desc": rank[1],
        "rank_color": rank[2],
        "rank_bg": rank[3],
    }


def check_rank_up_toast():
    # Rank (including शूर Mavla) is displayed exclusively on the Royal Certificate.
    return


def flush_pending_toast():
    msg = st.session_state.pop("_pending_toast", None)
    if msg:
        st.toast(msg)


def get_chapter_badge(chapter_key):
    is_sub = st.session_state.get(f"{chapter_key}_submitted", False)
    saved = st.session_state.get(f"{chapter_key}_saved_answers", {})
    if chapter_key == "Oath":
        if is_sub:
            return "✅ Oath Sealed!", "#007a29", "#e6ffe6"
        return "✨ Ready to Pledge", "#993300", "#fff5eb"

    total = (
        len(questions["Lineage"][0]["blanks"])
        if chapter_key == "Lineage"
        else len(questions[chapter_key])
    )
    score = st.session_state.scores.get(chapter_key, 0)
    if is_sub:
        return f"✅ Completed • {score}/{total}", "#007a29", "#e6ffe6"
    if len(saved) > 0:
        return f"⏳ In Progress • {len(saved)}/{total}", "#0052cc", "#e6f2ff"
    return f"✨ {total} Challenges", "#555555", "rgba(255,255,255,0.78)"


def build_certificate_html(player_name, stats):
    safe_name = html.escape(player_name.upper())
    today_str = datetime.now().strftime("%d %B %Y")
    oath_text = st.session_state.get("Oath_answer", "").strip()
    oath_block = ""
    if oath_text:
        oath_block = f"""
        <div class="oath-box">
            <div class="oath-label">🔥 Solemn Oath of Swarajya</div>
            <div class="oath-quote">&ldquo;{html.escape(oath_text)}&rdquo;</div>
        </div>
        """

    rajmudra_b64 = get_asset_base64("Rajmudra3.png")
    if rajmudra_b64 is not None:
        seal_html = f'<div class="seal-img-wrap"><img src="data:image/png;base64,{rajmudra_b64}" alt="Rajmudra Royal Seal" class="seal-img" /></div>'
    else:
        seal_label = "GOLDEN ROYAL SEAL" if stats["chapters_done"] == 5 else "SWARAJYA HONOR SEAL"
        seal_html = f'<div class="seal">{seal_label}</div>'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Swarajya Quest Certificate - {safe_name}</title>
<style>
  body {{
    font-family: Georgia, 'Times New Roman', serif;
    background: #2b1808;
    margin: 0;
    padding: 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .print-btn {{
    margin-bottom: 18px;
    padding: 10px 24px;
    font-size: 16px;
    font-weight: bold;
    color: #fff;
    background: linear-gradient(180deg, #ff7a1a, #cc4400);
    border: 2px solid #ffd27f;
    border-radius: 10px;
    cursor: pointer;
  }}
  .cert {{
    max-width: 820px;
    width: 100%;
    background: radial-gradient(circle at top, #fffdf5, #fff3d1);
    border: 10px double #b8860b;
    border-radius: 18px;
    padding: 36px 42px;
    box-sizing: border-box;
    box-shadow: 0 18px 45px rgba(0,0,0,0.55);
    color: #2c1a0a;
    text-align: center;
  }}
  .banner {{
    color: #b34700;
    letter-spacing: 3px;
    font-size: 15px;
    font-weight: bold;
    text-transform: uppercase;
  }}
  h1 {{
    margin: 10px 0 6px 0;
    font-size: 38px;
    color: #8b0000;
  }}
  .sub {{
    font-size: 18px;
    font-style: italic;
    color: #5c3a16;
    margin-bottom: 22px;
  }}
  .name {{
    font-size: 36px;
    font-weight: 900;
    color: #cc5200;
    border-bottom: 3px solid #d4af37;
    display: inline-block;
    padding: 4px 26px 8px 26px;
    margin: 8px 0 18px 0;
  }}
  .rank-pill {{
    display: inline-block;
    background: #fff8dc;
    border: 2.5px solid #d4af37;
    border-radius: 30px;
    padding: 8px 22px;
    font-size: 20px;
    font-weight: bold;
    color: #7a4900;
    margin-bottom: 22px;
  }}
  .scores {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(145px, 1fr));
    gap: 10px;
    margin: 18px 0 22px 0;
  }}
  .score-item {{
    background: rgba(255,255,255,0.8);
    border: 1.5px solid #e0b861;
    border-radius: 10px;
    padding: 10px;
  }}
  .score-item strong {{ display: block; font-size: 13px; color: #555; }}
  .score-item span {{ font-size: 19px; font-weight: 900; color: #8b0000; }}
  .oath-box {{
    background: #fff8e6;
    border-left: 6px solid #cc0000;
    border-radius: 8px;
    padding: 14px 18px;
    margin: 18px 0;
    text-align: left;
  }}
  .oath-label {{ font-weight: bold; color: #990000; margin-bottom: 6px; }}
  .oath-quote {{ font-style: italic; font-size: 16px; line-height: 1.5; }}
  .footer {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-top: 28px;
    padding-top: 16px;
    border-top: 1.5px dashed #c99a2e;
    font-size: 14px;
    color: #555;
    flex-wrap: wrap;
    gap: 12px;
  }}
  .seal {{
    width: 96px;
    height: 96px;
    border-radius: 50%;
    background: radial-gradient(circle, #ff6b35, #990000);
    border: 4px dashed #ffd27f;
    color: #fff8dc;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    font-weight: 900;
    letter-spacing: 0.6px;
    padding: 8px;
    box-sizing: border-box;
    text-align: center;
  }}
  .seal-img-wrap {{
    display: flex;
    align-items: center;
    justify-content: center;
  }}
  .seal-img {{
    width: 110px;
    height: 110px;
    object-fit: contain;
    filter: drop-shadow(0 3px 6px rgba(139, 69, 0, 0.35));
  }}
  @media print {{
    body {{ background: #fff; padding: 0; }}
    .print-btn {{ display: none; }}
    .cert {{ box-shadow: none; }}
  }}
</style>
</head>
<body>
  <button class="print-btn" onclick="window.print()">🖨️ Print / Save as PDF</button>
  <div class="cert">
    <div class="banner">🚩 Swarajya Quest • Certificate of Valor 🚩</div>
    <h1>Royal Citation of Honor</h1>
    <div class="sub">Proudly presented in celebration of courage, curiosity, and devotion to Swarajya to</div>
    <div class="name">{safe_name}</div>
    <div><span class="rank-pill">{html.escape(stats['rank_title'])} &bull; Swarajya Score: {stats['pct']}%</span></div>
    <div class="scores">
      <div class="score-item"><strong>👑 Family of Bhosales</strong><span>{st.session_state.scores.get('Lineage', 0)} / {len(questions['Lineage'][0]['blanks'])}</span></div>
      <div class="score-item"><strong>👑 Birth of a Lion</strong><span>{st.session_state.scores.get('Early_Years', 0)} / {len(questions['Early_Years'])}</span></div>
      <div class="score-item"><strong>🗡️ Guess the Weapon</strong><span>{st.session_state.scores.get('Weapons', 0)} / {len(questions['Weapons'])}</span></div>
      <div class="score-item"><strong>⛰️ Capture of Torna</strong><span>{st.session_state.scores.get('Torna', 0)} / {len(questions['Torna'])}</span></div>
      <div class="score-item"><strong>🔥 Oath of Swarajya</strong><span>{'Sealed ✅' if stats['oath_done'] else 'Pending'}</span></div>
    </div>
    {oath_block}
    <div class="footer">
      <div><strong>Date Awarded:</strong><br>{today_str}</div>
      {seal_html}
      <div><strong>Swarajya Quest</strong><br><em>Concept and Design by Arya Kanikdale</em></div>
    </div>
  </div>
</body>
</html>"""


def build_oath_scroll_html(player_name, oath_text):
    safe_name = html.escape(player_name.upper())
    safe_oath = html.escape(oath_text).replace("\n", "<br>")
    today_str = datetime.now().strftime("%d %B %Y")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Oath of Swarajya - {safe_name}</title>
<style>
  body {{
    font-family: Georgia, serif;
    background: #2b0f0a;
    margin: 0;
    padding: 24px;
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .print-btn {{
    margin-bottom: 16px;
    padding: 10px 22px;
    font-size: 15px;
    font-weight: bold;
    color: #fff;
    background: #b30000;
    border: 2px solid #ffd27f;
    border-radius: 10px;
    cursor: pointer;
  }}
  .scroll {{
    max-width: 720px;
    width: 100%;
    background: linear-gradient(180deg, #fffaf0, #fcecc9);
    border: 8px double #b30000;
    border-radius: 18px;
    padding: 36px;
    box-sizing: border-box;
    text-align: center;
    color: #2b1808;
  }}
  h1 {{ color: #8b0000; margin-top: 0; }}
  .oath-body {{
    font-size: 20px;
    line-height: 1.7;
    font-style: italic;
    background: rgba(255,255,255,0.75);
    border-left: 6px solid #cc5200;
    padding: 20px;
    border-radius: 8px;
    text-align: left;
    margin: 22px 0;
  }}
  .sig {{
    margin-top: 24px;
    font-weight: bold;
    color: #8b0000;
    font-size: 18px;
  }}
  .foot {{
    margin-top: 22px;
    font-size: 13px;
    color: #555;
    border-top: 1px dashed #c99a2e;
    padding-top: 12px;
  }}
  @media print {{
    body {{ background: #fff; padding: 0; }}
    .print-btn {{ display: none; }}
  }}
</style>
</head>
<body>
  <button class="print-btn" onclick="window.print()">🖨️ Print / Save Oath Scroll</button>
  <div class="scroll">
    <h1>🔥 Solemn Oath of Swarajya 🔥</h1>
    <div>Inspired by Chhatrapati Shivaji Maharaj at Raireshwar (1645)</div>
    <div class="oath-body">&ldquo;{safe_oath}&rdquo;</div>
    <div class="sig">🛡️ Pledged by Warrior {safe_name} &bull; {today_str}</div>
    <div class="foot">Swarajya Quest • Concept and Design by Arya Kanikdale</div>
  </div>
</body>
</html>"""


# --- BACKGROUND IMAGE & RESPONSIVE CSS FUNCTION ---
def set_background(image_file):
    encoded_string = get_asset_base64(image_file)
    shared_css = """
            .block-container {
                background-color: rgba(255, 255, 255, 0.92);
                padding: 1.5rem;
                border-radius: 15px;
                box-shadow: 0px 0px 24px rgba(0,0,0,0.8);
                margin-top: 1rem;
                max-width: 95%;
            }
            .main-title {
                font-size: 36px;
                color: #ff6600;
                font-weight: 900;
                text-align: center;
                margin-bottom: 14px;
                text-shadow: 1px 1px 3px rgba(0,0,0,0.2);
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
            }
            .intro-title {
                font-size: 50px;
            }
            .intro-subtitle {
                font-size: 22px;
                text-align: center;
                margin-bottom: 28px;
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
                margin-bottom: 12px;
            }
            .quest-banner {
                background: linear-gradient(90deg, #fff5e6 0%, #ffebd6 50%, #fff5e6 100%);
                border: 2.5px solid #ff9933;
                border-radius: 14px;
                padding: 12px 18px;
                margin-bottom: 20px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                box-shadow: 0 3px 10px rgba(204, 82, 0, 0.12);
            }
            .quest-banner-rank {
                font-size: 18px;
                font-weight: 900;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
            }
            .quest-banner-sub {
                font-size: 13px;
                color: #555;
                font-weight: 600;
            }
            .quest-banner-score {
                font-size: 16px;
                font-weight: 900;
                color: #8b0000;
                background: #ffffff;
                border: 2px solid #ff9933;
                border-radius: 20px;
                padding: 5px 14px;
            }
            .warrior-name-banner {
                background: linear-gradient(90deg, #ffeedc 0%, #fff6ea 50%, #ffeedc 100%);
                border: 2.5px solid #ff9933;
                border-radius: 14px;
                padding: 10px 20px;
                display: flex;
                justify-content: center;
                align-items: center;
                gap: 10px;
                box-shadow: 0 3px 10px rgba(204, 82, 0, 0.14);
            }
            .warrior-name-label {
                font-size: 18px;
                font-weight: 900;
                color: #cc5200;
                letter-spacing: 0.5px;
            }
            .warrior-name-value {
                font-size: 22px;
                font-weight: 900;
                color: #2c1a0a;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif;
            }
            .level-card {
                box-sizing: border-box;
                padding: 14px 12px;
                border-radius: 15px;
                text-align: center;
                box-shadow: 3px 4px 10px rgba(0,0,0,0.15);
                margin-bottom: 10px;
                min-height: 192px;
                height: auto;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                gap: 6px;
                overflow: hidden;
                transition: transform 0.18s ease, box-shadow 0.18s ease;
            }
            .level-card:hover {
                transform: translateY(-3px);
                box-shadow: 4px 8px 16px rgba(0,0,0,0.2);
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
            .level-card-status {
                font-size: 12px;
                font-weight: 800;
                padding: 3px 10px;
                border-radius: 20px;
                margin-top: 4px;
                border: 1.5px solid rgba(0,0,0,0.12);
                display: inline-block;
            }
            .lore-box {
                background: linear-gradient(90deg, #fffaf0 0%, #fff3d6 100%);
                border-left: 5px solid #d4af37;
                border-radius: 8px;
                padding: 10px 14px;
                margin: 6px 0 12px 0;
                font-size: 15px;
                color: #3a2610;
                line-height: 1.5;
            }
            .lore-box strong {
                color: #8a5200;
            }
            .match-result-card {
                border-radius: 14px;
                padding: 14px 16px;
                margin-bottom: 12px;
                box-shadow: 0 3px 10px rgba(0, 0, 0, 0.08);
            }
            .match-result-card.ok {
                background: linear-gradient(90deg, #f0fff4 0%, #e6ffed 100%);
                border: 2px solid #2eb85c;
            }
            .match-result-card.wrong {
                background: linear-gradient(90deg, #fff5f5 0%, #ffe8e8 100%);
                border: 2px solid #d93025;
            }
            .match-result-header {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 8px;
                margin-bottom: 6px;
            }
            .match-result-pair {
                font-family: Georgia, 'Times New Roman', serif;
                font-size: 17px;
                font-weight: 900;
                color: #2c1a0a;
            }
            .match-result-badge {
                font-size: 13px;
                font-weight: 900;
                padding: 4px 11px;
                border-radius: 999px;
            }
            .match-result-badge.ok {
                background: #2eb85c;
                color: #ffffff;
            }
            .match-result-badge.wrong {
                background: #cc0000;
                color: #ffffff;
            }
            .match-result-detail {
                font-size: 14.5px;
                color: #444;
                margin-bottom: 4px;
                font-weight: 600;
            }
            .oath-scroll-card {
                background: linear-gradient(180deg, #fffaf0 0%, #fcecc9 100%);
                border: 6px double #b30000;
                border-radius: 18px;
                padding: 28px 32px;
                margin: 16px 0;
                box-shadow: 0 8px 24px rgba(139, 0, 0, 0.2);
                text-align: center;
            }
            .oath-scroll-heading {
                font-family: 'Georgia', serif;
                font-size: 28px;
                font-weight: 900;
                color: #8b0000;
                margin-bottom: 12px;
            }
            .oath-scroll-text {
                font-family: 'Georgia', serif;
                font-size: 20px;
                font-style: italic;
                line-height: 1.7;
                color: #2c1a0a;
                background: rgba(255,255,255,0.75);
                border-left: 6px solid #cc5200;
                padding: 18px;
                border-radius: 8px;
                text-align: left;
                margin: 14px 0;
            }
            .oath-scroll-sign {
                font-size: 16px;
                font-weight: 900;
                color: #8b0000;
                margin-top: 12px;
            }
            .timeline-card {
                background: linear-gradient(180deg, #fffdf7 0%, #fff4db 100%);
                border: 4px solid #cc5200;
                border-radius: 18px;
                padding: 28px;
                margin-top: 12px;
                box-shadow: 0 8px 22px rgba(0,0,0,0.16);
            }
            .timeline-year {
                display: inline-block;
                background: #cc5200;
                color: #fff;
                font-weight: 900;
                font-size: 18px;
                padding: 4px 16px;
                border-radius: 20px;
                margin-bottom: 8px;
            }
            .timeline-title {
                font-family: 'Georgia', serif;
                font-size: 30px;
                font-weight: 900;
                color: #7a1f00;
                margin: 4px 0;
            }
            .timeline-place {
                font-size: 16px;
                font-weight: 700;
                color: #8a5200;
                margin-bottom: 14px;
            }
            .timeline-body {
                font-family: 'Georgia', serif;
                font-size: 19px;
                line-height: 1.7;
                color: #2c1a0a;
            }
            .timeline-lesson {
                margin-top: 16px;
                background: #fff8dc;
                border-left: 6px solid #d4af37;
                padding: 12px 16px;
                border-radius: 6px;
                font-size: 17px;
                font-weight: 800;
                color: #7a4900;
            }
            .rajmudra-seal {
                max-width: 440px;
                margin: 18px auto;
                padding: 28px 24px;
                background: radial-gradient(circle, #6b2d0c 0%, #3d1605 100%);
                border: 6px double #ffd27f;
                border-radius: 24px;
                color: #ffe8a3;
                text-align: center;
                box-shadow: 0 10px 28px rgba(0,0,0,0.45);
                font-family: 'Georgia', serif;
            }
            .rajmudra-sanskrit {
                font-size: 24px;
                font-weight: 900;
                line-height: 1.8;
                text-shadow: 0 1px 3px rgba(0,0,0,0.6);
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
            .streak-pill {
                display: inline-block;
                background: linear-gradient(90deg, #ff6600, #cc0000);
                color: #fff;
                font-weight: 900;
                font-size: 14px;
                padding: 4px 12px;
                border-radius: 20px;
                margin-bottom: 8px;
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
                font-size: 15px !important;
            }
            div[class*="st-key-ff_"] button:hover {
                filter: brightness(1.04) !important;
                transform: translateY(-2px) !important;
            }

            /* --- SEE YOUR SCORE BUTTON --- */
            div[class*="st-key-score_panel_btn"] button {
                background: linear-gradient(180deg, #ff8533 0%, #cc5200 100%) !important;
                border: 2px solid #993d00 !important;
                border-radius: 14px !important;
                box-shadow: 0 4px 0 #7a2e00, 0 6px 12px rgba(153, 61, 0, 0.25), inset 0 1px 0 rgba(255, 255, 255, 0.4) !important;
                transition: transform 0.14s ease, filter 0.14s ease !important;
            }
            div[class*="st-key-score_panel_btn"] button p,
            div[class*="st-key-score_panel_btn"] button span {
                color: #ffffff !important;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif !important;
                font-weight: 900 !important;
                font-size: 16px !important;
                text-shadow: 0 1px 2px rgba(0, 0, 0, 0.3) !important;
            }
            div[class*="st-key-score_panel_btn"] button:hover {
                filter: brightness(1.07) !important;
                transform: translateY(-2px) !important;
            }
            .landscape-note {
                background-color: #fff8e6;
                border: 2px dashed #cc5200;
                border-radius: 12px;
                padding: 10px 16px;
                margin: 14px auto 0 auto;
                text-align: center;
                font-size: 15px;
                font-weight: 800;
                color: #7a2e00;
            }
            iframe[height="0"] {
                display: none !important;
            }

            /* --- ROYAL CERTIFICATE CTA BUTTON --- */
            div[class*="st-key-cert_cta"] button {
                background: linear-gradient(180deg, #f5c542 0%, #c48800 100%) !important;
                border: 2.5px solid #8a5200 !important;
                border-radius: 14px !important;
                box-shadow: 0 4px 0 #6b3f00, 0 6px 14px rgba(138, 82, 0, 0.3) !important;
                transition: transform 0.14s ease, filter 0.14s ease !important;
            }
            div[class*="st-key-cert_cta"] button p,
            div[class*="st-key-cert_cta"] button span {
                color: #3d1c00 !important;
                font-family: 'Comic Sans MS', 'Trebuchet MS', 'Segoe UI', Roboto, sans-serif !important;
                font-weight: 900 !important;
                font-size: 17px !important;
            }
            div[class*="st-key-cert_cta"] button:hover {
                filter: brightness(1.06) !important;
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
                    margin-bottom: 10px !important;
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
                .quest-banner {
                    padding: 10px 12px !important;
                    justify-content: center !important;
                    text-align: center !important;
                }
                .quest-banner-rank {
                    font-size: 16px !important;
                }
                .quest-banner-score {
                    font-size: 14px !important;
                }
                .warrior-name-banner {
                    padding: 8px 12px !important;
                }
                .warrior-name-label {
                    font-size: 15px !important;
                }
                .warrior-name-value {
                    font-size: 18px !important;
                }
                .level-card {
                    min-height: 135px !important;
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
                .oath-scroll-card {
                    padding: 18px 14px !important;
                }
                .oath-scroll-heading {
                    font-size: 22px !important;
                }
                .oath-scroll-text {
                    font-size: 16px !important;
                    padding: 12px !important;
                }
                .timeline-card {
                    padding: 16px 14px !important;
                }
                .timeline-title {
                    font-size: 22px !important;
                }
                .timeline-body {
                    font-size: 16px !important;
                }
                .rajmudra-sanskrit {
                    font-size: 18px !important;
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
                    font-size: 14px;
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


# --- INITIALIZE / RESET SESSION STATE ---
def init_or_reset_state(keep_player=False):
    existing_player = st.session_state.get("player_name", "") if keep_player else ""
    next_lineage_attempt = st.session_state.get("lineage_attempt", 0) + 1

    prefixes = (
        "guess_",
        "ch_",
        "Early_Years_",
        "Torna_",
        "Oath_",
        "Lineage_",
        "lineage_",
        "Weapons_",
        "weapon_form_",
        "streak_",
    )
    for key in list(st.session_state.keys()):
        if key.startswith(prefixes) or "answer" in key or "input" in key:
            del st.session_state[key]

    st.session_state.scores = {"Weapons": 0, "Lineage": 0, "Early_Years": 0, "Oath": 0, "Torna": 0}
    st.session_state.player_name = existing_player
    st.session_state.current_page = "Level_Menu" if existing_player else "Introduction"
    st.session_state.weapon_guess_index = 0
    st.session_state.lineage_attempt = next_lineage_attempt
    st.session_state.lineage_selected_seal = None
    st.session_state.show_score_panel = False
    st.session_state._trigger_open_sidebar = False
    st.session_state.pop("_pending_toast", None)

    for chapter in questions.keys():
        st.session_state[f"{chapter}_submitted"] = False
        st.session_state[f"{chapter}_check_unattempted"] = False

    _ensure_lineage_card_order()


# Ensure global safeguards exist
if "initialized" not in st.session_state or "current_page" not in st.session_state:
    init_or_reset_state()
    st.session_state.initialized = True

if "weapon_guess_index" not in st.session_state:
    st.session_state.weapon_guess_index = 0

if "lineage_attempt" not in st.session_state:
    st.session_state.lineage_attempt = 0


# --- CALLBACK FUNCTIONS ---
def navigate_to(page_name):
    st.session_state.current_page = page_name


def retry_chapter(chapter_key):
    st.session_state.scores[chapter_key] = 0
    st.session_state[f"{chapter_key}_submitted"] = False
    st.session_state[f"{chapter_key}_check_unattempted"] = False
    st.session_state.pop(f"{chapter_key}_user_answers", None)
    st.session_state.pop(f"{chapter_key}_saved_answers", None)
    st.session_state.pop(f"streak_{chapter_key}", None)

    if chapter_key == "Weapons":
        st.session_state.weapon_guess_index = 0
        for i in range(len(questions[chapter_key])):
            st.session_state.pop(f"guess_{i}", None)
    elif chapter_key == "Lineage":
        for blank in questions["Lineage"][0]["blanks"]:
            st.session_state.pop(f"ch_{blank['id']}", None)
            st.session_state.pop(f"ch_{blank['id']}_locked", None)
        st.session_state.lineage_attempt = st.session_state.get("lineage_attempt", 0) + 1
        st.session_state.lineage_selected_seal = None
        st.session_state.pop("lineage_card_order", None)
        _ensure_lineage_card_order()
    elif chapter_key == "Oath":
        st.session_state.pop(f"{chapter_key}_input", None)
        st.session_state.pop(f"{chapter_key}_answer", None)
    else:
        for i in range(len(questions.get(chapter_key, []))):
            st.session_state.pop(f"{chapter_key}_{i}", None)
            st.session_state.pop(f"{chapter_key}_{i}_locked", None)


def apply_oath_starter(starter_text):
    st.session_state["Oath_input"] = starter_text


def open_score_panel():
    st.session_state.show_score_panel = True
    st.session_state._trigger_open_sidebar = True


def close_score_panel():
    st.session_state.show_score_panel = False
    st.session_state._trigger_open_sidebar = False


def expand_sidebar_if_requested():
    if st.session_state.pop("_trigger_open_sidebar", False):
        components.html(
            """
            <script>
            (function() {
                function tryExpand(attempts) {
                    try {
                        var doc = window.parent.document;
                        var sidebar = doc.querySelector('section[data-testid="stSidebar"]');
                        var isCollapsed = !sidebar || sidebar.getAttribute('aria-expanded') === 'false' || sidebar.getBoundingClientRect().width < 20;
                        if (isCollapsed) {
                            var btn =
                                doc.querySelector('[data-testid="stExpandSidebarButton"] button') ||
                                doc.querySelector('button[data-testid="stExpandSidebarButton"]') ||
                                doc.querySelector('[data-testid="collapsedControl"] button') ||
                                doc.querySelector('button[aria-label*="Open sidebar" i]') ||
                                doc.querySelector('button[aria-label*="Expand sidebar" i]');
                            if (btn) {
                                btn.click();
                                return;
                            }
                        } else {
                            return;
                        }
                    } catch (e) {}
                    if (attempts > 0) {
                        setTimeout(function() { tryExpand(attempts - 1); }, 120);
                    }
                }
                tryExpand(12);
            })();
            </script>
            """,
            height=0,
        )


def render_page_top_bar(back_key):
    col_back, col_score, _ = st.columns([1.2, 1.5, 3.3], vertical_alignment="center")
    with col_back:
        st.button("🔙 Back to Map", key=back_key, on_click=navigate_to, args=("Level_Menu",), width="stretch")
    with col_score:
        st.button("🌟 See Your Score", key=f"score_panel_btn_{back_key}", type="secondary", on_click=open_score_panel, width="stretch")


# --- LEFT SIDEBAR: PROFILE & DECORATIVE SCOREBOARD (OPENED VIA 'SEE YOUR SCORE') ---
if st.session_state.player_name and st.session_state.get("show_score_panel", False):
    safe_name = html.escape(st.session_state.player_name.upper())
    stats = get_progress_stats()

    if st.sidebar.button("🔄 Reclaim Swarajya", type="secondary", width="stretch"):
        init_or_reset_state(keep_player=True)
        st.rerun()
    if st.sidebar.button("👤 New Warrior", type="secondary", width="stretch"):
        init_or_reset_state(keep_player=False)
        st.rerun()
    st.sidebar.write("---")

    st.sidebar.markdown(
        (
            '<div style="background-color: #ffeedc; padding: 15px; border-radius: 15px; border: 3px solid #ff9933; text-align: center; margin-bottom: 14px;">'
            "<div style='color: #cc5200; text-align: center; font-size: 26px; font-weight: 900; margin: 0;'>🛡️ WARRIOR</div>"
            f"<div style='text-align: center; color: #333; font-weight: 900; font-size: 23px; margin: 4px 0 0 0;'>{safe_name}</div>"
            "</div>"
        ),
        unsafe_allow_html=True,
    )

    st.sidebar.progress(stats["pct"] / 100.0, text=f"Swarajya Score: {stats['pct']}%")
    st.sidebar.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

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
            (
                f'<div style="background-color: {bg}; padding: 10px; border-radius: 10px; border: 2px solid {border}; margin-bottom: 10px;">'
                f'<div style="font-size: 15px; font-weight: bold; color: #333; margin-bottom: 4px;">{emoji} {title}</div>'
                f'<div style="font-size: 19px; font-weight: 900; color: {border}; text-align: right;">{score} / {total}</div>'
                "</div>"
            ),
            unsafe_allow_html=True,
        )

    score_box("👑", "Family of Bhosales", st.session_state.scores.get("Lineage", 0), total_lineage, "#fff0b3", "#7A4900")
    score_box("👑", "Birth of a Lion", st.session_state.scores.get("Early_Years", 0), total_early_years, "#e6f2ff", "#0066cc")
    score_box("🗡️", "Guess the Weapon", st.session_state.scores.get("Weapons", 0), total_weapons, "#e6ffe6", "#009933")

    oath_status = "Sealed ✅" if st.session_state.get("Oath_submitted") else "-"
    st.sidebar.markdown(
        (
            '<div style="background-color: #ffe6e6; padding: 10px; border-radius: 10px; border: 2px solid #cc0000; margin-bottom: 10px;">'
            '<div style="font-size: 15px; font-weight: bold; color: #333; margin-bottom: 4px;">🔥 Oath of Swarajya</div>'
            f'<div style="font-size: 19px; font-weight: 900; color: #cc0000; text-align: right;">{oath_status}</div>'
            "</div>"
        ),
        unsafe_allow_html=True,
    )

    score_box("⛰️", "Capture of Torna", st.session_state.scores.get("Torna", 0), total_torna, "#f2e6ff", "#6600cc")

    st.sidebar.write("---")
    st.sidebar.button(
        "🏅 Royal Certificate",
        key="sidebar_cert_btn",
        type="primary",
        on_click=navigate_to,
        args=("Certificate",),
        width="stretch",
    )
    st.sidebar.button(
        "✖️ Hide Score Panel",
        key="sidebar_hide_btn",
        type="secondary",
        on_click=close_score_panel,
        width="stretch",
    )


def render_mobile_hud():
    if st.session_state.player_name:
        safe_name = html.escape(st.session_state.player_name.upper())
        stats = get_progress_stats()
        st.markdown(
            (
                '<div class="mobile-hud">'
                f'<div class="mobile-hud-top">🛡️ {safe_name} &nbsp;|&nbsp; 🌟 Swarajya Score: {stats["pct"]}% ({stats["earned_quiz"]}/{stats["possible_quiz"]})</div>'
                '<div class="mobile-hud-tip">Tap "See Your Score" to open your Warrior &amp; Proud Wins panel</div>'
                "</div>"
            ),
            unsafe_allow_html=True,
        )


# --- HELPER TO RENDER COMPACT LEVEL CARDS ---
def render_level_card(title, subtitle, icon, bg_color, border_color, target_page, button_label="PLAY", text_color=None):
    title_color = text_color or border_color
    subtitle_html = f'<div class="level-card-subtitle">📅 {subtitle}</div>' if subtitle else ""
    badge_text, badge_fg, badge_bg = get_chapter_badge(target_page)

    card_html = (
        f'<div class="level-card" style="background-color: {bg_color}; border: 4px solid {border_color};">'
        f'<div class="level-card-icon">{icon}</div>'
        f'<div class="level-card-title" style="color: {title_color};">{title}</div>'
        f'{subtitle_html}'
        f'<div class="level-card-status" style="color: {badge_fg}; background-color: {badge_bg};">{badge_text}</div>'
        "</div>"
    )
    st.markdown(card_html, unsafe_allow_html=True)
    st.button(button_label, key=f"btn_{target_page}", type="secondary", on_click=navigate_to, args=(target_page,), width="stretch")
    st.markdown("<br>", unsafe_allow_html=True)


# --- LEVEL MENU RENDERER ---
def render_level_menu():
    stats = get_progress_stats()
    st.markdown('<div class="main-title">📜 Choose Your Adventure Level!</div>', unsafe_allow_html=True)

    safe_warrior_name = html.escape(st.session_state.player_name.upper())
    banner_col1, banner_col2 = st.columns([1.2, 2.8], vertical_alignment="center")
    with banner_col1:
        st.button(
            "🌟 See Your Score",
            key="score_panel_btn_menu",
            type="secondary",
            on_click=open_score_panel,
            width="stretch",
        )
    with banner_col2:
        st.markdown(
            (
                '<div class="warrior-name-banner">'
                '<span class="warrior-name-label">🛡️ WARRIOR:</span>'
                f'<span class="warrior-name-value">{safe_warrior_name}</span>'
                "</div>"
            ),
            unsafe_allow_html=True,
        )
    st.markdown("<div style='height: 14px;'></div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        render_level_card("Family of Bhosales", "15th to 17th Century", "👑", "#fff0b3", "#7A4900", "Lineage", "📜 Discover")
    with col2:
        render_level_card("Guess the Weapon", "", "🗡️", "#e6ffe6", "#009933", "Weapons", "⚔️ Sharpen Your Strategy")
    with col3:
        render_level_card("Capture of Torna", "Year 1646", "⛰️", "#f2e6ff", "#6600cc", "Torna", "🚩 March to Win")

    st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

    _, col4, col5, _ = st.columns([1, 2, 2, 1])
    with col4:
        render_level_card("Birth of a Lion", "1630 - 1645", "👑", "#e6f2ff", "#0066cc", "Early_Years", "🦁 Be Curious")
    with col5:
        render_level_card("Oath of Swarajya", "Year 1645", "🔥", "#ffe6e6", "#cc0000", "Oath", "🔥 It's All Yours")

    # --- HALL OF VALOR / ROYAL CERTIFICATE CTA ---
    _, cert_col, _ = st.columns([1, 2, 1])
    with cert_col:
        cert_label = (
            "🏆 Claim Your Golden Royal Certificate!"
            if stats["chapters_done"] == 5
            else "🏅 View & Download Your Warrior Certificate"
        )
        st.button(
            cert_label,
            key="cert_cta_map",
            type="secondary",
            on_click=navigate_to,
            args=("Certificate",),
            width="stretch",
        )

    # --- SECRETS OF SWARAJYA SECTION (FUN FACTS & EXPLORERS) ---
    st.markdown("<hr style='border: 2px dashed #ff9933; margin: 28px 0 18px 0;'>", unsafe_allow_html=True)
    st.markdown(
        "<div class='secrets-heading'>✨ Secrets &amp; Chronicles of Swarajya ✨</div>",
        unsafe_allow_html=True,
    )

    ff1, ff2, ff3, ff4 = st.columns(4)
    with ff1:
        st.button("⭐ True Wealth", key="ff_wealth", width="stretch", type="secondary", on_click=navigate_to, args=("Fun_Fact",))
    with ff2:
        st.button("⭐ Afzal Khan Strategy", key="ff_afzal", width="stretch", type="secondary", on_click=navigate_to, args=("Fun_Fact_Afzal",))
    with ff3:
        st.button("🔱 The Royal Seal", key="ff_rajmudra", width="stretch", type="secondary", on_click=navigate_to, args=("Fun_Fact_Rajmudra",))
    with ff4:
        st.button("🗺️ Swarajya Timeline", key="ff_timeline", width="stretch", type="secondary", on_click=navigate_to, args=("Timeline",))


# --- WEAPONS LEVEL RENDERER (HINTS + LORE + SMOOTH NEXT BUTTON) ---
def render_weapon_guess(chapter_key):
    total_weapons = len(questions[chapter_key])
    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state:
        st.session_state[saved_key] = {}

    if st.session_state.weapon_guess_index >= total_weapons:
        st.session_state[f"{chapter_key}_submitted"] = True
        score = st.session_state.scores[chapter_key]
        st.success(f"🎉 Awesome job {st.session_state.player_name}! You guessed {score} out of {total_weapons} weapons correctly.")
        if score >= 4:
            st.balloons()

        with st.expander("📖 Review the Royal Armory & Weapon Facts", expanded=False):
            for i, w in enumerate(questions[chapter_key]):
                user_ans = st.session_state[saved_key].get(i, "-")
                is_right = matches_any_answer(user_ans, w["answers"])
                icon = "✅" if is_right else "❌"
                st.markdown(
                    f"**{i + 1}. {w['answers'][0].title()}** {icon} — *Your guess:* `{user_ans}`  \n"
                    f"📜 {w['fact']}"
                )
                if i < total_weapons - 1:
                    st.write("---")

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Try Guessing Again", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")
        return

    idx = st.session_state.weapon_guess_index
    q_data = questions[chapter_key][idx]
    answered_count = len(st.session_state[saved_key])
    st.progress(answered_count / total_weapons, text=f"Armory Progress: {answered_count} / {total_weapons} identified")

    streak = st.session_state.get(f"streak_{chapter_key}", 0)
    if streak >= 2:
        st.markdown(f"<div class='streak-pill'>🔥 {streak} Correct in a Row!</div>", unsafe_allow_html=True)

    st.markdown(f"<h3 style='color: #0066cc;'>Question {idx + 1} of {total_weapons}</h3>", unsafe_allow_html=True)
    st.markdown(f"**{q_data['label']}**")

    img_bytes = load_asset_bytes(q_data["image_path"])
    if img_bytes is not None:
        st.image(img_bytes, width=300)
    else:
        st.warning(f"⚠️ Image '{q_data['image_path']}' not found in the directory.")

    if idx not in st.session_state[saved_key]:
        with st.expander("💡 Need a Clue?", expanded=False):
            st.info(q_data["hint"])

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
            is_correct = matches_any_answer(cleaned_guess, q_data["answers"])

            if is_correct:
                new_streak = st.session_state.get(f"streak_{chapter_key}", 0) + 1
                st.session_state[f"streak_{chapter_key}"] = new_streak
                if new_streak == 3:
                    st.session_state["_pending_toast"] = "🔥 Hat-trick! 3 Weapons Identified in a Row!"
            else:
                st.session_state[f"streak_{chapter_key}"] = 0

            st.session_state.scores[chapter_key] = sum(
                1
                for q_idx, guess in st.session_state[saved_key].items()
                if matches_any_answer(guess, questions[chapter_key][q_idx]["answers"])
            )
            check_rank_up_toast()
            st.rerun()
    else:
        saved_guess = st.session_state[saved_key][idx]
        if matches_any_answer(saved_guess, q_data["answers"]):
            st.success(f"✅ Correct! It is indeed a **{q_data['answers'][0].title()}**.")
        else:
            st.error(f"❌ Well Tried, but the correct answer is **{q_data['answers'][0].title()}**.")

        st.markdown(
            f"<div class='lore-box'><strong>📜 Royal Armory Fact:</strong> {q_data['fact']}</div>",
            unsafe_allow_html=True,
        )

        next_label = "➡️ Next Weapon" if idx + 1 < total_weapons else "🏆 View Armory Score"
        if st.button(next_label, key=f"next_weapon_{idx}", type="primary"):
            st.session_state.weapon_guess_index = idx + 1
            st.rerun()


# --- LINEAGE LEVEL RENDERER (PURE PICK-AND-DROP MATCH THE PAIR + IN-PLACE GREEN/RED DROP ZONES) ---
def _finalize_lineage_submission(chapter_key, submitted_matches, blanks):
    valid_ids = {b["id"] for b in blanks}
    cleaned = {
        slot_id: card_id
        for slot_id, card_id in (submitted_matches or {}).items()
        if slot_id in valid_ids and card_id in valid_ids
    }
    st.session_state[f"{chapter_key}_saved_answers"] = cleaned
    score = sum(1 for b in blanks if cleaned.get(b["id"]) == b["id"])
    st.session_state.scores[chapter_key] = score
    st.session_state[f"{chapter_key}_check_unattempted"] = False
    st.session_state[f"{chapter_key}_submitted"] = True
    check_rank_up_toast()


def _render_lineage_tap_fallback(chapter_key, blanks, is_submitted):
    """Graceful fallback for older Streamlit versions without components.v2, with Green/Red Drop Zone grading."""
    saved_key = f"{chapter_key}_saved_answers"
    saved_matches = st.session_state[saved_key]
    card_order = _ensure_lineage_card_order()
    card_lookup = {b["id"]: b for b in blanks}
    selected_seal = st.session_state.get("lineage_selected_seal")

    if is_submitted:
        for idx, blank in enumerate(blanks, start=1):
            picked_id = saved_matches.get(blank["id"])
            picked_name = card_lookup[picked_id]["pair_name"] if picked_id in card_lookup else "Not Placed"
            is_ok = picked_id == blank["id"]
            bg = "#1e8e3e" if is_ok else "#c62828"
            badge = "✅ Correct" if is_ok else f"❌ Incorrect • Correct: {blank['pair_name']}"
            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:center;gap:12px;'
                f'background:#fffdf6;border:2px solid {bg};border-radius:12px;padding:10px 14px;margin-bottom:8px;">'
                f'<strong>{idx}. {html.escape(blank["slot_title"])}</strong>'
                f'<div style="background:{bg};color:#fff;font-weight:900;border-radius:10px;padding:8px 14px;">'
                f'{html.escape(picked_name)} &nbsp;|&nbsp; {html.escape(badge)}</div></div>',
                unsafe_allow_html=True,
            )
        return

    st.info(
        "🪙 **Interactive Match-the-Pair Mode:** Upgrade to Streamlit 1.51+ for full Pick-and-Drop dragging. "
        "Here, pick a Royal Name Seal on the right, then click its Drop Zone on the left."
    )

    col_left, col_right = st.columns([1.25, 1])

    with col_left:
        st.markdown("#### 🌳 Family Tree Drop Zones")
        for idx, blank in enumerate(blanks, start=1):
            slot_id = blank["id"]
            placed_id = saved_matches.get(slot_id)
            placed_text = f"🔱 {card_lookup[placed_id]['pair_name']}" if placed_id in card_lookup else "⬇️ Drop Royal Name Here"
            btn_col, clr_col = st.columns([5, 1], vertical_alignment="center")
            with btn_col:
                if st.button(
                    f"{idx}. {blank['slot_title']}  ➔  {placed_text}",
                    key=f"fb_slot_{slot_id}",
                    width="stretch",
                ):
                    if selected_seal:
                        for k, v in list(saved_matches.items()):
                            if v == selected_seal:
                                del saved_matches[k]
                        saved_matches[slot_id] = selected_seal
                        st.session_state.lineage_selected_seal = None
                        st.rerun()
            with clr_col:
                if placed_id and st.button("✕", key=f"fb_clr_{slot_id}", width="stretch"):
                    del saved_matches[slot_id]
                    st.rerun()

    with col_right:
        st.markdown("#### 🪙 Royal Name Seals")
        placed_set = set(saved_matches.values())
        remaining = [cid for cid in card_order if cid not in placed_set]
        if not remaining:
            st.success("🛡️ All 5 Drop Zones filled! Click Submit Answers below.")
        else:
            for cid in remaining:
                c = card_lookup[cid]
                is_sel = selected_seal == cid
                label = f"{'✅ ' if is_sel else '🔱 '}{c['pair_name']} ({c['pair_meta']})"
                if st.button(label, key=f"fb_seal_{cid}", width="stretch"):
                    st.session_state.lineage_selected_seal = None if is_sel else cid
                    st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("✅ Submit Answers", type="primary", width="stretch"):
        missing = [f"#{i} ({b['slot_title']})" for i, b in enumerate(blanks, start=1) if b["id"] not in saved_matches]
        if missing:
            st.warning(f"⚠️ Please match all 5 Family Tree Drop Zones before submitting! Still empty: {', '.join(missing)}")
        else:
            _finalize_lineage_submission(chapter_key, saved_matches, blanks)
            st.rerun()


def render_lineage(chapter_key):
    q_data = questions[chapter_key][0]
    blanks = q_data["blanks"]
    total_blanks = len(blanks)
    card_lookup = {b["id"]: b for b in blanks}
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)

    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state or not isinstance(st.session_state[saved_key], dict):
        st.session_state[saved_key] = {}

    st.markdown(f"**{q_data['q']}**")

    image_filename = "Shivaji_Family_Tree2.png"
    img_bytes = load_asset_bytes(image_filename)
    if img_bytes is not None:
        st.image(
            img_bytes,
            width="stretch",
            caption="Study the Bhosale Royal Family Tree above, then pick & drop each Royal Name Seal into its matching Drop Zone below (tap fullscreen icon to zoom on mobile).",
        )
    else:
        st.warning(f"⚠️ '{image_filename}' not found in the directory.")

    if not is_submitted:
        with st.expander("💡 Need Hints for the Royal Family Tree?", expanded=False):
            for idx, blank in enumerate(blanks, start=1):
                st.markdown(f"**{idx}. {blank['slot_title']}:** {blank['hint']}")

    st.markdown("<div style='height: 6px;'></div>", unsafe_allow_html=True)

    dnd_component = _get_lineage_dnd_component()
    if dnd_component is not None:
        card_order = _ensure_lineage_card_order()
        payload = {
            "attempt_id": st.session_state.get("lineage_attempt", 0),
            "submitted": is_submitted,
            "slots": [
                {
                    "num": idx,
                    "id": b["id"],
                    "slot_title": b["slot_title"],
                    "era_tag": b["era_tag"],
                    "correct_name": b["pair_name"],
                }
                for idx, b in enumerate(blanks, start=1)
            ],
            "cards": [
                {
                    "id": b["id"],
                    "name": b["pair_name"],
                    "meta": b["pair_meta"],
                }
                for b in blanks
            ],
            "card_order": card_order,
            "initial_matches": dict(st.session_state[saved_key]),
        }

        result = dnd_component(
            data=payload,
            key=f"lineage_match_v4_{st.session_state.get('lineage_attempt', 0)}",
            on_submitted_change=lambda: None,
        )

        if not is_submitted:
            submitted_payload = _extract_v2_field(result, "submitted", None)
            if isinstance(submitted_payload, dict) and len(submitted_payload) == total_blanks:
                _finalize_lineage_submission(chapter_key, submitted_payload, blanks)
                st.rerun()
    else:
        _render_lineage_tap_fallback(chapter_key, blanks, is_submitted)

    if is_submitted:
        score = st.session_state.scores[chapter_key]
        if score == total_blanks:
            st.success(f"🏆 Royal Mastery! All {score} out of {total_blanks} Drop Zones turned Green!")
        elif score >= 4:
            st.success(f"🎉 Awesome job! You matched {score} out of {total_blanks} royal pairs correctly!")
        else:
            st.warning(f"You matched {score} out of {total_blanks} royal pairs. Check the Red Drop Zones above and try again!")

        if score >= 4:
            st.balloons()

        with st.expander("📖 Read Royal Lineage Historical Notes", expanded=False):
            for idx, blank in enumerate(blanks, start=1):
                picked_id = st.session_state[saved_key].get(blank["id"])
                picked_name = card_lookup[picked_id]["pair_name"] if picked_id in card_lookup else "Not Matched"
                ok = picked_id == blank["id"]
                st.markdown(
                    f"**{idx}. {blank['slot_title']} → {blank['pair_name']}** {'✅' if ok else '❌'}  \n"
                    f"*Your drop:* `{picked_name}`  \n"
                    f"📜 {blank['fact']}"
                )
                if idx < total_blanks:
                    st.write("---")

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Play Match-the-Pair Again", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- REUSABLE MCQ QUIZ RENDERER (PROGRESS + STREAK + LORE + REVIEW SHEET) ---
def render_quiz(chapter_key):
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)
    check_unattempted = st.session_state.get(f"{chapter_key}_check_unattempted", False)
    total_q = len(questions[chapter_key])

    saved_key = f"{chapter_key}_saved_answers"
    if saved_key not in st.session_state:
        st.session_state[saved_key] = {}

    if not is_submitted:
        answered_count = len(st.session_state[saved_key])
        st.progress(answered_count / total_q, text=f"Quest Progress: {answered_count} / {total_q} answered")

        streak = st.session_state.get(f"streak_{chapter_key}", 0)
        if streak >= 2:
            st.markdown(f"<div class='streak-pill'>🔥 {streak} Correct in a Row!</div>", unsafe_allow_html=True)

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
                    clean_pick = ans.replace("**", "")
                    if clean_pick == q["ans"]:
                        new_streak = st.session_state.get(f"streak_{chapter_key}", 0) + 1
                        st.session_state[f"streak_{chapter_key}"] = new_streak
                        if new_streak in (3, 5, 10):
                            st.session_state["_pending_toast"] = f"🔥 Unstoppable! {new_streak} Correct Answers in a Row!"
                    else:
                        st.session_state[f"streak_{chapter_key}"] = 0

                    st.session_state.scores[chapter_key] = sum(
                        1
                        for idx, qq in enumerate(questions[chapter_key])
                        if st.session_state[saved_key].get(idx, "").replace("**", "") == qq["ans"]
                    )
                    check_rank_up_toast()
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
                if q.get("fact"):
                    st.markdown(
                        f"<div class='lore-box'><strong>📜 Historical Insight:</strong> {q['fact']}</div>",
                        unsafe_allow_html=True,
                    )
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
                check_rank_up_toast()
                st.rerun()
    else:
        score = st.session_state.scores[chapter_key]
        if score >= 7:
            st.success(f"🎯 Excellent job! You scored {score}/{total_q}.")
            st.balloons()
        else:
            st.warning(f"You scored {score}/{total_q}. Review the history below and try again to improve your score!")

        with st.expander("📖 Review Full Answer Sheet & Historical Facts", expanded=False):
            for i, q in enumerate(questions[chapter_key]):
                picked = st.session_state[saved_key].get(i, "").replace("**", "")
                ok = picked == q["ans"]
                st.markdown(
                    f"**{q['q']}** {'✅' if ok else '❌'}  \n"
                    f"*Your answer:* `{picked or '-'}` | *Correct answer:* **{q['ans']}**  \n"
                    f"📜 {q.get('fact', '')}"
                )
                if i < total_q - 1:
                    st.write("---")

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Retake Quiz", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- OATH RENDERER (INSPIRATION STARTERS + ROYAL PARCHMENT SCROLL + DOWNLOAD) ---
def render_descriptive_chapter(chapter_key):
    is_submitted = st.session_state.get(f"{chapter_key}_submitted", False)
    q = questions[chapter_key][0]["q"]
    st.markdown(f"**{q}**")

    if not is_submitted:
        st.caption("Need inspiration? Tap a spark below to start your oath, then make it your own:")
        s1, s2, s3 = st.columns(3)
        with s1:
            st.button(
                "🇮🇳 For My Country",
                key="oath_spark_1",
                width="stretch",
                on_click=apply_oath_starter,
                args=("I pledge to serve my nation with honesty, protect our environment, and stand up for what is right because ",),
            )
        with s2:
            st.button(
                "📚 For Knowledge & Growth",
                key="oath_spark_2",
                width="stretch",
                on_click=apply_oath_starter,
                args=("I pledge to stay curious every day, work hard with discipline, and use my knowledge to help others because ",),
            )
        with s3:
            st.button(
                "🤝 For Courage & Kindness",
                key="oath_spark_3",
                width="stretch",
                on_click=apply_oath_starter,
                args=("I pledge to respect my family, stay brave in tough moments, and treat every person with fairness because ",),
            )

        ans = st.text_area("Write your Oath:", key=f"{chapter_key}_input", height=150, placeholder="I pledge to...")
        if st.button("🔥 Seal the Oath", type="primary", width="stretch"):
            if len(ans.strip()) < 5:
                st.warning("Please write a few meaningful words to seal your oath!")
            else:
                st.session_state[f"{chapter_key}_answer"] = ans.strip()
                st.session_state[f"{chapter_key}_submitted"] = True
                check_rank_up_toast()
                st.rerun()
    else:
        oath_val = st.session_state.get(f"{chapter_key}_answer", "")
        safe_oath = html.escape(oath_val).replace("\n", "<br>")
        safe_name = html.escape(st.session_state.player_name.upper())
        today_str = datetime.now().strftime("%d %B %Y")

        st.success("✅ Your solemn oath has been sealed in the annals of Swarajya!")
        st.markdown(
            f"""
            <div class="oath-scroll-card">
                <div class="oath-scroll-heading">🔥 Royal Scroll of Swarajya 🔥</div>
                <div class="oath-scroll-text">&ldquo;{safe_oath}&rdquo;</div>
                <div class="oath-scroll-sign">🛡️ Pledged by Warrior {safe_name} &bull; {today_str}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.balloons()

        oath_html = build_oath_scroll_html(st.session_state.player_name, oath_val)
        st.download_button(
            "📜 Download Printable Oath Scroll",
            data=oath_html,
            file_name=f"Swarajya_Oath_{re.sub(r'[^A-Za-z0-9]+', '_', st.session_state.player_name.strip())}.html",
            mime="text/html",
            width="stretch",
        )

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            st.button("🔄 Re-write Oath", on_click=retry_chapter, args=(chapter_key,), width="stretch")
        with col2:
            st.button("🗺️ Return to Level Map", type="primary", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- INTERACTIVE TIMELINE RENDERER ---
def render_timeline_page():
    st.markdown('<div class="level-title">🗺️ Interactive Swarajya Timeline (1630 – 1674)</div>', unsafe_allow_html=True)
    st.markdown("**Slide across the milestones to walk through the extraordinary journey of Chhatrapati Shivaji Maharaj:**")

    years = [f"{ev['year']} — {ev['icon']} {ev['title']}" for ev in TIMELINE_EVENTS]
    selected_label = st.select_slider("Choose a milestone:", options=years, value=years[0])
    ev = TIMELINE_EVENTS[years.index(selected_label)]

    st.markdown(
        f"""
        <div class="timeline-card">
            <div class="timeline-year">📅 {ev['year']}</div>
            <div class="timeline-title">{ev['icon']} {ev['title']}</div>
            <div class="timeline-place">📍 {ev['place']}</div>
            <div class="timeline-body">{ev['summary']}</div>
            <div class="timeline-lesson">✨ Leadership Takeaway: {ev['lesson']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("📜 View All Milestones at a Glance", expanded=False):
        for item in TIMELINE_EVENTS:
            st.markdown(f"**{item['year']} • {item['icon']} {item['title']}** (*{item['place']}*) — {item['summary']}")


# --- ROYAL SEAL (RAJMUDRA) SECRET PAGE ---
def render_rajmudra_page():
    st.markdown(
        """<div class="fun-fact-card" style="background-color: rgba(255, 250, 240, 0.96); border: 5px solid #8a5200;">
<div class="fun-fact-title" style="color: #7a4900;">🔱 The Royal Seal — Rajmudra 🔱</div>
<div class="fun-fact-subtitle" style="color: #8b0000;">"A timeless Sanskrit promise of people-first leadership"</div>
<div class="rajmudra-seal">
  <div class="rajmudra-sanskrit">
    प्रतिपच्चंद्रलेखेव वर्धिष्णुर्विश्ववंदिता ।<br>
    शाहसूनोः शिवस्यैषा मुद्रा भद्राय राजते ॥
  </div>
</div>
</div>""",
        unsafe_allow_html=True,
    )
    st.markdown("<br>", unsafe_allow_html=True)
    tab_en, tab_mr, tab_why = st.tabs(["🇬🇧 English Meaning", "🚩 Marathi Meaning", "💡 Why It Was Special"])
    with tab_en:
        st.info(
            "**“Like the crescent moon of the first day, growing ever brighter and revered by the whole world, "
            "this Royal Seal of Shivaji, son of Shahaji, shines solely for the welfare of the people.”**"
        )
    with tab_mr:
        st.info(
            "**“प्रतिपदेच्या चंद्रकोरीप्रमाणे सतत वाढत जाणारी आणि साऱ्या विश्वाला वंदनीय असणारी, "
            "शहाजीपुत्र शिवाजींची ही राजमुद्रा केवळ लोककल्याणासाठीच शोभून दिसते.”**"
        )
    with tab_why:
        st.success(
            "When almost every royal court in India used Persian for official seals and decrees, "
            "young Shivaji Maharaj's Rajmudra was inscribed in **Sanskrit**—making a bold statement of cultural pride, "
            "independence, and duty toward the common people."
        )


# --- ROYAL CERTIFICATE OF VALOR PAGE ---
def render_certificate_page():
    stats = get_progress_stats()
    safe_name = html.escape(st.session_state.player_name.upper())
    today_str = datetime.now().strftime("%d %B %Y")

    st.markdown('<div class="level-title">🏅 Hall of Valor — Royal Certificate</div>', unsafe_allow_html=True)

    if stats["chapters_done"] < 5:
        st.info(
            f"You have completed **{stats['chapters_done']} of 5** quests so far! "
            "You can download your current Warrior Certificate right now, or complete all 5 quests for full Swarajya honor."
        )
    else:
        st.success("🎉 Glorious Victory! You have completed every quest in Swarajya Quest and earned the **Royal Rajmudra Certificate**!")
        st.balloons()

    oath_val = st.session_state.get("Oath_answer", "").strip()
    oath_preview = (
        f'<div style="background:#fff8e6;border-left:5px solid #cc0000;border-radius:8px;padding:12px 16px;margin:16px 0;text-align:left;font-style:italic;">'
        f'<strong style="color:#990000;font-style:normal;">🔥 Your Sealed Oath:</strong><br>&ldquo;{html.escape(oath_val)}&rdquo;</div>'
        if oath_val
        else ""
    )

    rajmudra_b64 = get_asset_base64("Rajmudra3.png")
    if rajmudra_b64 is not None:
        preview_seal_html = (
            f'<img src="data:image/png;base64,{rajmudra_b64}" alt="Rajmudra Royal Seal" '
            'style="width: 105px; height: 105px; object-fit: contain; filter: drop-shadow(0 3px 6px rgba(139, 69, 0, 0.35));" />'
        )
    else:
        st.warning("⚠️ 'Rajmudra3.png' not found in the repository directory. Showing fallback seal.")
        seal_badge = "🏆 GOLDEN ROYAL SEAL" if stats["chapters_done"] == 5 else "🛡️ SWARAJYA HONOR SEAL"
        preview_seal_html = f'<strong style="color:#8b0000;">{seal_badge}</strong>'

    cert_card_html = (
        '<div style="background: radial-gradient(circle at top, #fffdf5, #fff2cc); border: 8px double #b8860b; border-radius: 18px; padding: 30px 24px; text-align: center; box-shadow: 0 10px 28px rgba(0,0,0,0.25); color: #2c1a0a; font-family: Georgia, serif;">'
        '<div style="color: #b34700; letter-spacing: 2px; font-size: 14px; font-weight: 900; text-transform: uppercase;">🚩 Swarajya Quest • Certificate of Valor 🚩</div>'
        '<div style="font-size: 34px; font-weight: 900; color: #8b0000; margin: 8px 0 4px 0;">Royal Citation of Honor</div>'
        '<div style="font-size: 17px; font-style: italic; color: #5c3a16; margin-bottom: 14px;">Proudly awarded for courage, strategy, and historical mastery to</div>'
        f'<div style="font-size: 32px; font-weight: 900; color: #cc5200; border-bottom: 3px solid #d4af37; display: inline-block; padding: 2px 24px 6px 24px; margin-bottom: 14px;">{safe_name}</div>'
        '<div style="margin-bottom: 16px;">'
        f'<span style="display:inline-block; background:{stats["rank_bg"]}; color:{stats["rank_color"]}; border:2px solid {stats["rank_color"]}; border-radius:25px; padding:6px 18px; font-size:17px; font-weight:900;">{stats["rank_title"]} &bull; Swarajya Score: {stats["pct"]}%</span>'
        "</div>"
        '<div style="font-size: 16px; font-weight: bold; color: #333; margin-bottom: 8px;">'
        f'👑 Lineage: {st.session_state.scores.get("Lineage", 0)}/{len(questions["Lineage"][0]["blanks"])} &nbsp;|&nbsp; '
        f'👑 Birth of a Lion: {st.session_state.scores.get("Early_Years", 0)}/{len(questions["Early_Years"])} &nbsp;|&nbsp; '
        f'🗡️ Weapons: {st.session_state.scores.get("Weapons", 0)}/{len(questions["Weapons"])} &nbsp;|&nbsp; '
        f'⛰️ Torna: {st.session_state.scores.get("Torna", 0)}/{len(questions["Torna"])} &nbsp;|&nbsp; '
        f'🔥 Oath: {"Sealed ✅" if stats["oath_done"] else "Pending"}'
        "</div>"
        f"{oath_preview}"
        '<div style="margin-top: 20px; padding-top: 14px; border-top: 1.5px dashed #c99a2e; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; font-size: 14px; color: #555;">'
        f'<div style="text-align: left;"><strong>Date Awarded:</strong><br>{today_str}</div>'
        f'<div style="display: flex; align-items: center; justify-content: center;">{preview_seal_html}</div>'
        '<div style="text-align: right;"><strong>Swarajya Quest</strong><br><em>Concept and Design by Arya Kanikdale</em></div>'
        "</div>"
        "</div>"
    )
    st.markdown(cert_card_html, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    cert_html = build_certificate_html(st.session_state.player_name, stats)
    col_dl, col_map = st.columns(2)
    with col_dl:
        st.download_button(
            "📜 Download Printable Certificate (.html)",
            data=cert_html,
            file_name=f"Swarajya_Certificate_{re.sub(r'[^A-Za-z0-9]+', '_', st.session_state.player_name.strip())}.html",
            mime="text/html",
            type="primary",
            width="stretch",
        )
    with col_map:
        st.button("🗺️ Return to Level Map", on_click=navigate_to, args=("Level_Menu",), width="stretch")


# --- PAGE ROUTING LOGIC (SINGLE-SLOT CLEAN TRANSITION) ---
set_background("shivaji2.jpg")
flush_pending_toast()
expand_sidebar_if_requested()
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
            Step back in time to the 16th-17th century! Test your knowledge, guess ancient weapons, earn your Royal Certificate, and learn about India's greatest warrior king... <br><span class="intro-highlight">Chhatrapati Shivaji Maharaj</span>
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
            st.markdown(
                '<div class="landscape-note">📱 Note: Please use <strong>Landscape Mode</strong> on mobile devices for the best experience.</div>',
                unsafe_allow_html=True,
            )

        # Bottom-left credit on the Introduction panel
        st.markdown(
            """
            <div class="credit-text">
                Concept and Design by Arya Kanikdale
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
        render_page_top_bar("back_ff")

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
        render_page_top_bar("back_ff_afzal")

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

    elif st.session_state.current_page == "Fun_Fact_Rajmudra":
        render_mobile_hud()
        render_page_top_bar("back_ff_rajmudra")
        render_rajmudra_page()

    elif st.session_state.current_page == "Timeline":
        render_mobile_hud()
        render_page_top_bar("back_timeline")
        render_timeline_page()

    elif st.session_state.current_page == "Certificate":
        render_mobile_hud()
        render_page_top_bar("back_cert")
        render_certificate_page()

    elif st.session_state.current_page == "Weapons":
        render_mobile_hud()
        render_page_top_bar("back_wep")
        st.markdown('<div class="level-title">🗡️ Guess the Weapon</div>', unsafe_allow_html=True)
        render_weapon_guess("Weapons")

    elif st.session_state.current_page == "Lineage":
        render_mobile_hud()
        render_page_top_bar("back_lin")
        st.markdown('<div class="level-title">👑 Family of Bhosales</div>', unsafe_allow_html=True)
        render_lineage("Lineage")

    elif st.session_state.current_page == "Early_Years":
        render_mobile_hud()
        render_page_top_bar("back_ey")
        st.markdown('<div class="level-title">👑 Birth of a Lion</div>', unsafe_allow_html=True)
        render_quiz("Early_Years")

    elif st.session_state.current_page == "Oath":
        render_mobile_hud()
        render_page_top_bar("back_oath")
        st.markdown('<div class="level-title">🔥 Your Oath of Swarajya</div>', unsafe_allow_html=True)
        render_descriptive_chapter("Oath")

    elif st.session_state.current_page == "Torna":
        render_mobile_hud()
        render_page_top_bar("back_torna")
        st.markdown('<div class="level-title">⛰️ The Capture of Torna</div>', unsafe_allow_html=True)
        render_quiz("Torna")

    if st.session_state.current_page != "Introduction":
        st.markdown(
            """
            <div class="app-footer">
                Concept and Design by Arya Kanikdale
            </div>
            """,
            unsafe_allow_html=True,
        )
