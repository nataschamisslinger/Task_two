import streamlit as st
import pandas as pd #zum einlesen des CSV
import random # um karten zufällig auszuwählen

with st.sidebar:
    api_key = st.text_input(
        "UOS AI API-Key",
        type="password",
        key="uos_api_key",
        placeholder="sk-...",
    ).strip()

if not api_key:
    st.info("Please enter your Uni Osnabrück API key. If you don't have one, you can obtain it from https://ai-keys.uni-osnabrueck.de.")
    st.stop()

# pass the entered key
client = OpenAI(
    base_url="https://litellm.uni-osnabrueck.de/v1",
    api_key=api_key
)




st.set_page_config(page_title="AI Flashcard App")
st.title("AI based FlashCard App")
st.subheader("Upload your very own Flashcard Deck and get AI Feedback on your answers!")

st.write("**Instructions:**")

st.write("1. Create a CSV-File with two colums: Questions and Answers.")

st.write('''*Note: If you don't know how to create a CSV-File, just write the questions and corresponding answers 
in any text format and ask your AI of choice to
convert it into a .csv format with the following prompt: \
Turn this Text into a .csv file that can be used for a Flashcard app, create seperate columns for Questions and Answers*''')

#hier könnte man ein bsp einfügen:
example = pd.read_csv("Test_Capitals.csv")
st.dataframe(example)

st.write("2. Upload File")


st.write("3. Choose how many Questions you want to include in the quiz.")

st.write("4. Click the Start Button to start the Quiz")

st.write("5. View Stats")

st.divider(width="stretch")

# Datei Upload
uploaded_file = st.file_uploader("Upload your CSV File here:", type=".csv", 
                 accept_multiple_files=False, key=None, help="Please select a Standard .csv File", on_change="rerun", 
                 args=None, kwargs=None, max_upload_size=None, disabled=False, label_visibility="visible", width="stretch")

#Check for validity of the input. 
if uploaded_file is not None:
    file_name = uploaded_file.name
    if not file_name.lower().endswith(".csv"):
        st.error(f"Error: The file{file_name} is not a .csv File, please try again!")
    else:
        st.success(f"Success, the file {file_name} has been uploaded!")

        try:
            df = pd.read_csv(uploaded_file)
            st.subheader("Data Preview")
            st.write("File upload successful")
            st.dataframe(df.head)

        except pd.errors.ParserError:
            st.error("Error: The file could not be read, it is either corrupted or not a valid .csv file.")
        except Exception as e:
            st.error("Your file could not be read.")



st.write("*If you don't upload a file, the Quiz will start with an example-CSV if you press the start-button*")


st.divider(width="stretch")

# session state speichern für stats? st.session_state

#Anzahl der gewünschten Fragen (Mit Auswahl 5-10-15-20-ALL), wenn weniger als gewünschte Menge --> automatisch 'ALL'
# Start-Button (mit kurzer animation)
# Prüfen ob richtiges dateiformat, Fehler wenn keine .md datei oder das Format nicht auslesbar ist, Nichts hochgeladen wurde

option = st.selectbox(
    "How how many cards would you like to repeat today?",
    ("5", "10", "15", "20", "All"),
)

st.write("You selected:", option)

st.divider(width="stretch")

st.button("Start Quiz",type="secondary", icon=":material/check_circle:", icon_position="left", disabled=False, use_container_width=None, width="content")

# weiterleitung zur Game-Page
# Korrektes Anzeigen der Frage
# Eingabezeile für die Antwort des Users
# "Gimme a hint, pls" -Button (--> how can we make that work?)
# Frage Überstpringen -Button
# Vorzeitig Beenden button

# Antowrt Prüfen- Button
# --> LLM sollte dann Frage und Antwort abgleichen, wie macht man das sinnvoll?
# 1 pkt für ähnlich, 3 pkte für richtig
# Animation --> für 'Spaß' und extra Punkte, vllt sowas wie 'On fire' für Streaks

#Antowort anzeigen
#Ok-Button --> Nächste Frage

# Nach Abschluss der Fragerunde ( nach der letzten Frage soll ein Button: 'View stats' kommen )

#Stats:
# Rounds played (with Deck?)
#kann man sich das Deck merken?
# Richtig, Fast richtig, Falsch als Übesicht für diese Runde
#Overall ansicht?
# Cards learned today?

