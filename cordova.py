
import streamlit as st
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Jerson Basañe Cordova | Portfolio",
    page_icon="🎮",
    layout="wide"
)

# ---------------- IMAGE PATHS ----------------
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

def show_image(filename, caption=None):
    image_path = IMAGE_DIR / filename
    if image_path.exists():
        st.image(str(image_path), caption=caption, use_container_width=True)
    else:
        st.info(f"Add {filename} inside the images folder to display this image.")

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700;800&family=Roboto:wght@300;400;500;700&display=swap');

.stApp {
    background: #101116;
    color: #eeeeF4;
}

[data-testid="stSidebar"] {
    background: #191b24;
    border-right: 1px solid #343744;
}

[data-testid="stSidebar"] * {
    color: #eeeeF4;
}

h1, h2, h3 {
    font-family: 'Orbitron', sans-serif;
}

p, li, label {
    font-family: 'Roboto', sans-serif;
}

.hero {
    background: linear-gradient(120deg, #242735, #171923 65%, #401b29);
    border: 1px solid #48404c;
    border-left: 6px solid #ff405e;
    padding: 42px 35px;
    border-radius: 14px;
    margin-bottom: 25px;
}

.hero-label {
    color: #ff647b;
    font-size: 12px;
    letter-spacing: 4px;
    font-weight: bold;
}

.hero-name {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(28px, 5vw, 48px);
    line-height: 1.2;
    font-weight: 800;
    color: #ffffff;
    margin: 15px 0;
}

.hero-desc {
    color: #c2c5d0;
    font-size: 16px;
    max-width: 650px;
    line-height: 1.8;
}

.section-tag {
    color: #ff647b;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: bold;
}

.info-card {
    background: #1b1e29;
    border: 1px solid #363a49;
    border-radius: 12px;
    padding: 22px;
    min-height: 145px;
    margin-bottom: 12px;
}

.info-card h3 {
    color: #ff647b;
    font-size: 16px;
    margin-bottom: 12px;
}

.info-card p {
    color: #c4c7d2;
    line-height: 1.7;
    font-size: 14px;
}

.highlight {
    color: #ff647b;
    font-weight: bold;
}

hr {
    border-color: #363a49;
}

.stButton > button {
    background: #ff405e;
    color: white;
    border: none;
    border-radius: 7px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("<h2 style='color:#ff647b;'>JC.//PORTFOLIO</h2>", unsafe_allow_html=True)
    st.caption("PERSONAL DIGITAL PROFILE")
    st.markdown("---")

    show_image("profile.jpg", "Jerson Basañe Cordova")

    page = st.radio(
        "NAVIGATION",
        [
            "Home",
            "About Me",
            "Education",
            "Gaming",
            "Manga",
            "Interests",
            "Engineering"
        ]
    )

    st.markdown("---")
    st.caption("GAMER • MANGA READER • FUTURE ENGINEER")

# ---------------- HOME ----------------
if page == "Home":
    st.markdown("""
    <div class="hero">
        <div class="hero-label">WELCOME TO MY DIGITAL SPACE</div>
        <div class="hero-name">JERSON BASAÑE<br>CORDOVA</div>
        <div class="hero-desc">
            A personal portfolio showcasing my interests, hobbies, educational
            background, and curiosity about the world of engineering.
            Welcome to my corner of the digital world.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### PROFILE OVERVIEW")
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <h3>🎮 GAMING</h3>
            <p>Enjoying games, exploring different worlds, and taking on new challenges.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <h3>📖 MANGA</h3>
            <p>Reading manga and discovering stories, characters, and creative artwork.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <h3>⚙️ ENGINEERING</h3>
            <p>Exploring machines, technology, design, and how things work.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### A LITTLE ABOUT MY JOURNEY")
    st.write("""
    Every person has different interests and experiences that help shape who
    they become. This portfolio is a small introduction to mine. From enjoying
    video games and manga to learning about engineering, I am always open to
    discovering something new.
    """)

# ---------------- ABOUT ME ----------------
elif page == "About Me":
    st.markdown("<div class='section-tag'>01 / PERSONAL PROFILE</div>", unsafe_allow_html=True)
    st.title("About Me")
    st.markdown("---")

    left, right = st.columns([1, 1.5])

    with left:
        show_image("profile.jpg", "Jerson Basañe Cordova")

    with right:
        st.subheader("Getting to Know Me")
        st.write("""
        Hello! I am **Jerson Basañe Cordova**. I enjoy spending my free time
        playing games and reading manga. These hobbies allow me to explore
        different experiences, enjoy creative storytelling, and take a break
        from everyday responsibilities.

        I am also interested in learning more about different fields,
        especially engineering and technology. I believe that every new
        experience can teach me something valuable.
        """)

    st.markdown("### PERSONAL DETAILS")
    st.markdown("""
    - **Full Name:** Jerson Basañe Cordova
    - **Senior High School:** Bislig City National High School
    - **College:** North Eastern Mindanao State University (NEMSU)
    - **Hobbies:** Playing games and reading manga
    """)

# ---------------- EDUCATION ----------------
elif page == "Education":
    st.markdown("<div class='section-tag'>02 / ACADEMIC BACKGROUND</div>", unsafe_allow_html=True)
    st.title("My Education")
    st.write("The schools that are part of my educational journey.")

    st.markdown("---")
    st.subheader("01 — Senior High School")
    show_image("school.jpg", "Bislig City National High School")
    st.markdown("### Bislig City National High School")
    st.write("""
    My senior high school experience at Bislig City National High School
    has been an important part of my learning journey. It has helped me
    develop knowledge, build experiences, and prepare for the next stage
    of my education.
    """)

    st.markdown("---")
    st.subheader("02 — College")
    show_image("college.jpg", "North Eastern Mindanao State University")
    st.markdown("### North Eastern Mindanao State University (NEMSU)")
    st.write("""
    NEMSU represents the next chapter of my academic journey. College gives
    me the opportunity to expand my knowledge, develop useful skills, and
    explore subjects that can help me prepare for my future career.
    """)

# ---------------- GAMING ----------------
elif page == "Gaming":
    st.markdown("<div class='section-tag'>03 / PLAYER PROFILE</div>", unsafe_allow_html=True)
    st.title("Gaming Zone")
    st.write("A hobby that brings entertainment, challenges, and exciting experiences.")

    show_image("gaming.jpg", "Gaming — A world of challenges and adventures")

    st.markdown("### More Than Just a Game")
    st.write("""
    Playing games is one of the activities I enjoy during my free time.
    Games offer different experiences, from exploring virtual environments
    to completing challenges and improving strategies. They provide
    entertainment while encouraging problem-solving, patience, and creativity.
    """)

# ---------------- MANGA ----------------
elif page == "Manga":
    st.markdown("<div class='section-tag'>04 / STORY ARCHIVE</div>", unsafe_allow_html=True)
    st.title("Manga Collection")
    st.write("Exploring stories one chapter at a time.")

    show_image("manga.jpg", "Manga — Stories through art and imagination")

    st.markdown("### Why I Enjoy Reading Manga")
    st.write("""
    Reading manga is another hobby I enjoy because of its combination of
    storytelling and artwork. Each series introduces different characters,
    worlds, and ideas. It is a great way to relax, appreciate creativity,
    and experience stories from different perspectives.
    """)

# ---------------- INTERESTS ----------------
elif page == "Interests":
    st.markdown("<div class='section-tag'>05 / PERSONAL INTERESTS</div>", unsafe_allow_html=True)
    st.title("My Interests")

    st.markdown("### Sabong")
    st.write("""
    Sabong, also known as cockfighting, is a traditional activity found in
    some Filipino communities. It is an interest I have encountered as part
    of local culture and tradition.
    """)

    st.caption("This section describes a cultural interest and does not promote animal fighting or betting.")

# ---------------- ENGINEERING ----------------
elif page == "Engineering":
    st.markdown("<div class='section-tag'>06 / SCIENCE • DESIGN • INNOVATION</div>", unsafe_allow_html=True)
    st.title("Engineering & Technology")

    show_image("engineering.jpg", "Engineering — Turning ideas into practical solutions")

    st.markdown("### Exploring Mechanical Engineering")
    st.write("""
    Mechanical Engineering is a field focused on the design, development,
    operation, and improvement of machines and mechanical systems. It brings
    together mathematics, science, creativity, and problem-solving to create
    practical solutions.

    Some areas within this field include machine design, thermodynamics,
    manufacturing, automotive systems, and robotics.
    """)

    st.markdown("### What Makes Engineering Interesting?")
    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="info-card">
            <h3>⚙️ MACHINE DESIGN</h3>
            <p>Understanding how mechanical components work together to create useful machines and equipment.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">
            <h3>🚗 AUTOMOTIVE SYSTEMS</h3>
            <p>Learning about engines, vehicle components, and the technology behind transportation.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
            <h3>🤖 ROBOTICS</h3>
            <p>Exploring machines that combine mechanical systems, electronics, and programming.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="info-card">
            <h3>💡 INNOVATION</h3>
            <p>Using knowledge and creativity to develop solutions to real-world problems.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.write("""
    Engineering shows how ideas can become real solutions. It is a field
    that encourages curiosity, continuous learning, and the ability to
    understand how the world around us works.
    """)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#858999; padding:15px;">
    <p style="font-family:Orbitron; letter-spacing:2px; color:#ff647b;">
        JERSON BASAÑE CORDOVA
    </p>
    <p>PERSONAL PORTFOLIO • NEMSU</p>
    <p style="font-size:12px;">Designed with Streamlit</p>
</div>
""", unsafe_allow_html=True)
