import streamlit as st
import numpy as np
import pandas as pd
import requests
import math

# Sidebar Navigation
st.sidebar.title("Mitchel Saniel's Basic Streamlit App")
section = st.sidebar.radio(
    "Select a section to view:",
    ("Autobiography", "Portfolio", "Playground")
)

# Header
col1, col2 = st.columns([3, 1])

with col1:
    st.title("Mitchel Gabrielle Saniel")
    st.markdown(
        '<span style="color:gray; opacity:0.85;"><i>4th-Year BSIT Student in Cebu Institute of Technology - University</i></span>',
        unsafe_allow_html=True
    )

with col2:
    st.image("minji100.jpg", width=140)

st.markdown("---")

# Autobiography Section
if section == "Autobiography":
    st.subheader("Autobiography")
    st.write(
        """
            My name is Mitchel Gabrielle Saniel, and I am currently pursuing a degree in Information
            Technology. I go to Cebu Institute of Technology - University and is currently on my 4th year
            there.

            I was born on September 10, 2002, which makes me, at the time of writing, 23 years old. In our
            family, I am the eldest child. As a fun fact, like a programming language's variables and functions, our family 
            also has its own naming convention. My name starts with the letter m, right? Well, my father's name 
            is Marvin and my mother is Marie. I also have two little brothers called Mikelle and Mitch. 
            This makes us a family whose first names all start with an m.

            During my preschool and kindergarten years, I was enrolled to a catholic school. This school was literally
            sitting across a church. The thing I remember most about this time is that we students regularly get to see churchgoers
            and church folk like priests, acolytes, and nuns from behind the school gates and fences. Sometimes,
            these people would stop by our school and interact with us children. Some of them gave us snacks and some stopped by
            to play. It was definitely a fun and unique school experience.

            When I became an elementary student, I moved to another school. This time, it was a public school.
            The vibes here were totally different. There were a lot of mean kids and terrifying teachers in this
            school which made my school experience a bit unpleasant. Still, not everyone was like that. I was still
            able to make some good friends and memories here. The thing I liked about this school was that although
            it was a public school, it had a huge campus and the environment was clean. There were also a lot of
            food stalls selling all kinds of snacks like bread, fruits, fishballs, and more. You could never run out
            of choices during breaks. Overall, my experience here wasn't entirely bad.

            For my highschool years, I moved to another school which was also public. For me, this time was the
            most fun of my schooling years. This is also where I started to take studying more seriously. The friends
            I made during this time are still close to me today. During lunch breaks, we would always be eating together.
            When teachers asked us to form groups, we would all automatically get together. We would also hang out during
            weekends and holidays. I definitely understood why a lot of people say your highschool years are going to be
            one of your best years, and it was because you'll meet the people that you'll truly click with here. As for
            my studies, I became determined to be on the honor roll every quarter. I can't exactly remember why. It was 
            probably because I was trying to impress people. But still, aren't you supposed to give your best at school?
            
            Moving on to college, I think the determined part is now gone. 
            When I was new, I was shocked how much more difficult it is compared to highschool.
            Now, I just want to survive every semester.
            I'm fine with not being a top student anymore as long as I get to pass my subjects. 
            So far, I've been doing okay. I haven't failed any of my classes yet and I hope it stays that
            way until I graduate. Also, to be honest, I'm kind of afraid and uncertain of my career's future.
            The IT field is too broad and I haven't been able to figure out what I really want to do yet
            after graduating. Well, it is what it is. I'll figure it out as I go.
        """
    )

# Portfolio Section
if section == "Portfolio":
    st.subheader("Portfolio")
    st.markdown(
    '''
    <div style="display:flex;align-items:center;">
        <img src="https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png" width="25" style="margin-right:8px;">
        <a href="https://github.com/mortymier" target="_blank" style="font-size:1.2em;font-weight:600;text-decoration:none;color:inherit;">
            mortymier/github_repositories
        </a>
    </div>
    <div style="margin-bottom: 18px;"></div>
    ''',
    unsafe_allow_html=True
)

    github_username = "mortymier"
    url = f"https://api.github.com/users/{github_username}/repos"
    response = requests.get(url)

    repo_info = {
        "wildcats-claw": {
            "description": "Campus Laptop Allocation Website - a web application built with React + Spring Boot for efficiently managing laptop borrowing requests in the CCS office (CSIT321 AppDev Final Project)."
        },
        "wildocs-ai-v2": {
            "description": "AI-Powered Software Design Document Evaluator - a web application built with React (Vite) + Spring Boot for providing students and teachers a platform for submitting and receiving SDDs. Using AI, the SDD submissions are analyzed for its strenghts and weaknesses while also providing improvement suggestions (IT332 Research and Capstone 1 Project)."
        }
    }

    display_repos = list(repo_info.keys())

    card_style = """
        background-color: #f8f9fa;
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        padding: 20px;
        margin-bottom: 18px;
        border: 1px solid #e6e6e6;
    """

    if response.status_code == 200:
        repos = response.json()
        for repo in repos:
            if repo["name"] in display_repos:
                info = repo_info[repo["name"]]
                st.markdown(
                    f"""
                    <div style="{card_style}">
                        <div style="font-size:1.1em;font-weight:600;margin-bottom:4px;">
                            <a href="{repo['html_url']}" target="_blank">{repo['name']}</a>
                            <span style="color:#f5b50a;">&#9733; {repo['stargazers_count']}</span>
                        </div>
                        <div style="color:#444;">{info['description']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
    else:
        st.write("Failed to fetch repositories.")

# Playground Section
if section == "Playground":
    st.subheader("Playground")
    
    st.markdown("##### Pandas Table")
    st.write("Number of Black Flashes Landed:")
    st.write(pd.DataFrame({
        'Character':['Itadori Yuji', 'Satoru Gojo', 'Kento Nanami', 'Ryomen Sukuna', 'Mahito', 'Okkotsu Yuta', 'Aoi Todo', 'Nobara Kugisaki'],
        'Black Flashes': [19, 4, 4, 4, 2, 1, 1, 1]
    }))

    st.markdown("##### Charts")
    st.write("Cursed Spirit Sightings in the Last 30 Days:")

    if 'linechart_data' not in st.session_state:
        st.session_state['linechart_data'] = pd.DataFrame(
            np.random.randint(0, 30, (30, 3)),
            columns=['Tokyo', 'Kyoto', 'Sapporo']
        )

    linechart_data = st.session_state['linechart_data']
    st.line_chart(linechart_data)

    st.markdown("##### Widgets")
    st.write("Factorial Slider:")

    n = st.slider("Number:", min_value=1, max_value=100)
    st.write(f"Factorial of {n} is {math.factorial(n)}")