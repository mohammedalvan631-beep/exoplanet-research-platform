
import streamlit as st
import pandas as pd
import requests
import plotly.express as px
import math
import random

# ==========================================
# EXOPLANET - SPACE RESEARCH PLATFORM
# Built with Python and Streamlit
# ==========================================

st.set_page_config(
    page_title="EXOPLANET | Space Research",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# DESIGN
# ==========================================

st.markdown("""
<style>
.stApp {
    background: #070b18;
    color: #ffffff;
}
section[data-testid="stSidebar"] {
    background: #10182b;
}
h1, h2, h3 {
    color: #a7baff !important;
}
p, label {
    color: #c1cce0;
}
[data-testid="stMetric"] {
    background: #121d35;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #293958;
}
div.stButton > button {
    background: #657ff0;
    color: white;
    border-radius: 8px;
    border: none;
}
div.stButton > button:hover {
    background: #849aff;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# NASA DATA
# ==========================================

NASA_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"

@st.cache_data(ttl=3600, show_spinner=False)
def get_planet_data():

    query = """
    SELECT TOP 1000
        pl_name,
        hostname,
        discoverymethod,
        disc_year,
        sy_dist,
        pl_rade,
        pl_bmasse,
        pl_orbper
    FROM pscomppars
    WHERE default_flag = 1
    AND pl_name IS NOT NULL
    ORDER BY disc_year DESC
    """

    response = requests.get(
        NASA_URL,
        params={
            "query": query,
            "format": "json"
        },
        timeout=45
    )

    response.raise_for_status()

    data = pd.DataFrame(response.json())

    columns = [
        "disc_year",
        "sy_dist",
        "pl_rade",
        "pl_bmasse",
        "pl_orbper"
    ]

    for column in columns:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data = data.rename(columns={
        "pl_name": "Planet",
        "hostname": "Host Star",
        "discoverymethod": "Discovery Method",
        "disc_year": "Discovery Year",
        "sy_dist": "Distance (pc)",
        "pl_rade": "Radius (Earth radii)",
        "pl_bmasse": "Mass (Earth masses)",
        "pl_orbper": "Orbital Period (days)"
    })

    return data


# ==========================================
# LOAD DATA
# ==========================================

with st.spinner("Connecting to NASA Exoplanet Archive..."):

    try:
        df = get_planet_data()
        data_source = "NASA live data"
        data_error = None

    except Exception as error:

        # Clearly labelled demonstration data
        df = pd.DataFrame([
            {
                "Planet": "Proxima Centauri b",
                "Host Star": "Proxima Centauri",
                "Discovery Method": "Radial Velocity",
                "Discovery Year": 2016,
                "Distance (pc)": 1.30,
                "Radius (Earth radii)": None,
                "Mass (Earth masses)": 1.27,
                "Orbital Period (days)": 11.19
            },
            {
                "Planet": "51 Pegasi b",
                "Host Star": "51 Pegasi",
                "Discovery Method": "Radial Velocity",
                "Discovery Year": 1995,
                "Distance (pc)": 15.5,
                "Radius (Earth radii)": 13.9,
                "Mass (Earth masses)": 150,
                "Orbital Period (days)": 4.23
            },
            {
                "Planet": "Kepler-22 b",
                "Host Star": "Kepler-22",
                "Discovery Method": "Transit",
                "Discovery Year": 2011,
                "Distance (pc)": 190,
                "Radius (Earth radii)": 2.4,
                "Mass (Earth masses)": None,
                "Orbital Period (days)": 289.86
            },
            {
                "Planet": "WASP-12 b",
                "Host Star": "WASP-12",
                "Discovery Method": "Transit",
                "Discovery Year": 2008,
                "Distance (pc)": 427,
                "Radius (Earth radii)": 19.2,
                "Mass (Earth masses)": 465,
                "Orbital Period (days)": 1.09
            }
        ])

        data_source = "Demonstration data"
        data_error = str(error)

# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🌌 EXOPLANET")

st.sidebar.caption("SPACE RESEARCH PLATFORM")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Planet Explorer",
        "Planet Comparison",
        "Data Visualisation",
        "Physics Laboratory",
        "Research Library",
        "Space Quiz"
    ]
)

st.sidebar.divider()

st.sidebar.caption("DATA SOURCE")

st.sidebar.write(data_source)

if data_error:
    st.sidebar.warning(
        "NASA data could not be loaded. "
        "Demonstration data is being shown."
    )

st.sidebar.caption("Built with Python | 2026")


# ==========================================
# HOME PAGE
# ==========================================

if page == "Home":

    st.title("🌌 EXOPLANET")

    st.subheader(
        "Explore Worlds Beyond Our Solar System"
    )

    st.markdown("""
    Welcome to EXOPLANET, a student-built space
    research platform.

    Discover distant planets, investigate astronomical
    data and understand the physics of our universe.
    """)

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Records available",
        f"{len(df):,}"
    )

    col2.metric(
        "Discovery methods",
        df["Discovery Method"].nunique()
    )

    years = df["Discovery Year"].dropna()

    col3.metric(
        "Latest discovery year in data",
        int(years.max()) if not years.empty else "N/A"
    )

    st.divider()

    st.subheader("🚀 Start Exploring")

    a, b = st.columns(2)

    with a:
        st.info(
            "**Planet Explorer**\n\n"
            "Search and investigate exoplanets."
        )

        st.info(
            "**Planet Comparison**\n\n"
            "Compare mass, radius and orbital periods."
        )

    with b:
        st.info(
            "**Physics Laboratory**\n\n"
            "Explore Kepler's laws and orbital motion."
        )

        st.info(
            "**Research Library**\n\n"
            "Learn how astronomers discover planets."
        )

    st.caption(
        "Scientific note: The available dataset is a "
        "sample of NASA's confirmed planetary systems "
        "table, not a complete census of the universe."
    )


# ==========================================
# PLANET EXPLORER
# ==========================================

elif page == "Planet Explorer":

    st.title("🪐 Planet Explorer")

    st.write(
        "Search and investigate planets in the dataset."
    )

    search = st.text_input(
        "Search by planet or host star",
        placeholder="Example: Kepler"
    )

    methods = sorted(
        df["Discovery Method"].dropna().unique()
    )

    selected_method = st.selectbox(
        "Discovery method",
        ["All methods"] + methods
    )

    filtered = df.copy()

    if search:
        mask = (
            filtered["Planet"].str.contains(
                search, case=False, na=False
            )
            |
            filtered["Host Star"].str.contains(
                search, case=False, na=False
            )
        )
        filtered = filtered[mask]

    if selected_method != "All methods":
        filtered = filtered[
            filtered["Discovery Method"] == selected_method
        ]

    st.write(f"### {len(filtered)} planets found")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇ Download planet data as CSV",
        data=filtered.to_csv(index=False),
        file_name="exoplanet_data.csv",
        mime="text/csv"
    )

    if not filtered.empty:

        selected_planet = st.selectbox(
            "View a planet",
            filtered["Planet"].tolist()
        )

        planet = filtered[
            filtered["Planet"] == selected_planet
        ].iloc[0]

        st.divider()

        st.subheader(f"🌍 {selected_planet}")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Orbital period",
            f"{planet['Orbital Period (days)']:.2f} days"
            if pd.notna(planet["Orbital Period (days)"])
            else "Unknown"
        )

        c2.metric(
            "Mass",
            f"{planet['Mass (Earth masses)']:.2f} Earth masses"
            if pd.notna(planet["Mass (Earth masses)"])
            else "Unknown"
        )

        c3.metric(
            "Radius",
            f"{planet['Radius (Earth radii)']:.2f} Earth radii"
            if pd.notna(planet["Radius (Earth radii)"])
            else "Unknown"
        )

        st.write(
            "**Host star:**",
            planet["Host Star"]
        )

        st.write(
            "**Discovery method:**",
            planet["Discovery Method"]
        )


# ==========================================
# PLANET COMPARISON
# ==========================================

elif page == "Planet Comparison":

    st.title("⚖️ Planet Comparison")

    st.write(
        "Choose two planets and compare their properties."
    )

    available = df["Planet"].dropna().tolist()

    if len(available) < 2:
        st.warning("At least two planets are needed.")
    else:

        c1, c2 = st.columns(2)

        with c1:
            first = st.selectbox(
                "First planet",
                available,
                index=0
            )

        with c2:
            second = st.selectbox(
                "Second planet",
                available,
                index=1
            )

        p1 = df[df["Planet"] == first].iloc[0]
        p2 = df[df["Planet"] == second].iloc[0]

        if first == second:
            st.warning("Choose two different planets.")

        else:

            properties = [
                "Mass (Earth masses)",
                "Radius (Earth radii)",
                "Orbital Period (days)",
                "Distance (pc)"
            ]

            result = []

            for prop in properties:

                v1 = p1[prop]
                v2 = p2[prop]

                result.append({
                    "Property": prop,
                    first: v1,
                    second: v2
                })

            st.dataframe(
                pd.DataFrame(result),
                use_container_width=True,
                hide_index=True
            )

            st.caption(
                "Missing measurements are shown as blank."
            )


# ==========================================
# DATA VISUALISATION
# ==========================================

elif page == "Data Visualisation":

    st.title("📊 Astronomical Data Visualisation")

    st.write(
        "Explore relationships in the available planet data."
    )

    chart_type = st.selectbox(
        "Choose a scientific relationship",
        [
            "Planet Mass vs Radius",
            "Discovery Year",
            "Orbital Period Distribution",
            "Distance from Earth"
        ]
    )

    if chart_type == "Planet Mass vs Radius":

        chart_data = df.dropna(
            subset=[
                "Mass (Earth masses)",
                "Radius (Earth radii)"
            ]
        )

        if not chart_data.empty:

            fig = px.scatter(
                chart_data,
                x="Mass (Earth masses)",
                y="Radius (Earth radii)",
                hover_name="Planet",
                color="Discovery Method",
                title="Exoplanet Mass vs Radius"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.warning("Not enough measurements available.")

    elif chart_type == "Discovery Year":

        chart_data = df.dropna(
            subset=["Discovery Year"]
        )

        counts = (
            chart_data.groupby("Discovery Year")
            .size()
            .reset_index(name="Number of planets")
        )

        fig = px.bar(
            counts,
            x="Discovery Year",
            y="Number of planets",
            title="Planets in Dataset by Discovery Year"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    elif chart_type == "Orbital Period Distribution":

        chart_data = df.dropna(
            subset=["Orbital Period (days)"]
        )

        fig = px.histogram(
            chart_data,
            x="Orbital Period (days)",
            nbins=30,
            title="Distribution of Orbital Periods"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    elif chart_type == "Distance from Earth":

        chart_data = df.dropna(
            subset=["Distance (pc)"]
        )

        fig = px.histogram(
            chart_data,
            x="Distance (pc)",
            nbins=30,
            title="Distribution of Planetary System Distances"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.caption(
        "Charts represent the records currently loaded, "
        "not the entire known exoplanet population."
    )


# ==========================================
# PHYSICS LABORATORY
# ==========================================

elif page == "Physics Laboratory":

    st.title("🔬 Physics Laboratory")

    st.subheader("Kepler's Third Law")

    st.write("""
    Kepler's Third Law describes how a planet's
    orbital period depends on its average orbital
    distance from its star.
    """)

    st.latex(r"T^2 = a^3")

    st.write("""
    For a planet orbiting a Sun-like star:

    - T = Orbital period in Earth years.
    - a = Average orbital distance in AU.
    """)

    distance = st.slider(
        "Select orbital distance (AU)",
        min_value=0.1,
        max_value=10.0,
        value=1.0,
        step=0.1
    )

    period = math.sqrt(distance ** 3)

    c1, c2 = st.columns(2)

    c1.metric(
        "Orbital distance",
        f"{distance:.2f} AU"
    )

    c2.metric(
        "Calculated orbital period",
        f"{period:.2f} Earth years"
    )

    st.info(
        "This simplified model assumes the planet has "
        "negligible mass compared with a Sun-like star."
    )

    st.divider()

    st.subheader("Research Question")

    st.write("""
    How does increasing the distance from a star
    affect the orbital period of a planet?
    """)

    st.write(
        "Try different distances with the slider "
        "and observe the calculated period."
    )


# ==========================================
# RESEARCH LIBRARY
# ==========================================

elif page == "Research Library":

    st.title("📚 Space Research Library")

    topics = {

        "What are Exoplanets?": """
An exoplanet is a planet outside our Solar System.

Some orbit stars similar to our Sun, while others
orbit very different types of stars.

Scientists study these worlds to understand
how planetary systems form and evolve.
""",

        "Transit Method": """
The transit method detects a planet when it
passes in front of its host star.

The planet blocks a small amount of starlight.

Scientists measure the decrease in brightness
to learn about the planet's size and orbit.
""",

        "Radial Velocity Method": """
A planet's gravity can cause its host star
to move slightly.

Scientists observe changes in the star's
spectrum to measure this motion.

This can help estimate the planet's minimum mass.
""",

        "Gravitational Physics": """
Gravity is the attractive interaction between
objects with mass.

It plays a central role in the motion of planets,
moons, stars and galaxies.
""",

        "Habitable Zones": """
A habitable zone is the region around a star
where liquid water could potentially exist
on a planet's surface.

Being in this region does not prove that
a planet contains life.
"""
    }

    topic = st.selectbox(
        "Choose a research topic",
        list(topics.keys())
    )

    st.markdown("### " + topic)

    st.write(topics[topic])

    st.divider()

    st.subheader("Scientific Sources")

    st.markdown("""
    - [NASA Exoplanets](https://science.nasa.gov/exoplanets/)
    - [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/)
    - [European Space Agency](https://www.esa.int/Science_Exploration)
    """)


# ==========================================
# SPACE QUIZ
# ==========================================

elif page == "Space Quiz":

    st.title("🧠 Space Knowledge Quiz")

    questions = [
        {
            "question": "What is an exoplanet?",
            "options": [
                "A planet outside our Solar System",
                "A type of star",
                "A comet",
                "A galaxy"
            ],
            "answer": "A planet outside our Solar System"
        },
        {
            "question": "Which force governs planetary orbits?",
            "options": [
                "Friction",
                "Gravity",
                "Sound",
                "Electric current"
            ],
            "answer": "Gravity"
        },
        {
            "question": "Which method measures a star's tiny motion?",
            "options": [
                "Transit",
                "Radial Velocity",
                "Microscopy",
                "Reflection"
            ],
            "answer": "Radial Velocity"
        },
        {
            "question": "Which law relates orbital period to distance?",
            "options": [
                "Newton's First Law",
                "Ohm's Law",
                "Kepler's Third Law",
                "Boyle's Law"
            ],
            "answer": "Kepler's Third Law"
        }
    ]

    if "quiz_order" not in st.session_state:
        st.session_state.quiz_order = list(range(len(questions)))
        random.shuffle(st.session_state.quiz_order)
        st.session_state.quiz_index = 0
        st.session_state.quiz_score = 0
        st.session_state.quiz_answered = False

    index = st.session_state.quiz_index

    if index < len(questions):

        q = questions[
            st.session_state.quiz_order[index]
        ]

        st.progress(
            index / len(questions)
        )

        st.subheader(
            f"Question {index + 1} of {len(questions)}"
        )

        st.write(q["question"])

        selected = st.radio(
            "Choose your answer",
            q["options"],
            key=f"answer_{index}"
        )

        if st.button(
            "Submit Answer",
            disabled=st.session_state.quiz_answered
        ):

            st.session_state.quiz_answered = True

            if selected == q["answer"]:
                st.session_state.quiz_score += 1
                st.success("Correct! Excellent work.")
            else:
                st.error(
                    "Incorrect. Correct answer: " +
                    q["answer"]
                )

        if st.button(
            "Next Question",
            disabled=not st.session_state.quiz_answered
        ):

            st.session_state.quiz_index += 1
            st.session_state.quiz_answered = False
            st.rerun()

    else:

        st.success("Quiz completed!")

        st.metric(
            "Your final score",
            f"{st.session_state.quiz_score}/{len(questions)}"
        )

        if st.button("Restart Quiz"):

            for key in [
                "quiz_order",
                "quiz_index",
                "quiz_score",
                "quiz_answered"
            ]:
                del st.session_state[key]

            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="text-align:center; color:#8494b5; padding:20px">

<h3>🌌 EXOPLANET</h3>

Exploring the universe, one discovery at a time.

<br><br>

Student Space Research Project | 2026

</div>
""", unsafe_allow_html=True)
