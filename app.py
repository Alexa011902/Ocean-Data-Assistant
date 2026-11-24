import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from google import genai

# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Ocean Data Assistant",
    page_icon="🌊",
    layout="wide"
)

# -----------------------------------------
# APPLICATION HEADER
# -----------------------------------------

st.title("🌊 Ocean Data Assistant")

st.write(
    "Explore ocean data, understand environmental trends, "
    "and ask questions with the help of artificial intelligence."
)

st.info(
    "This application uses a simulated sample dataset "
    "for educational purposes. It does not represent "
    "actual ocean measurements."
)

# -----------------------------------------
# LOAD OCEAN DATASET
# -----------------------------------------

@st.cache_data
def load_data():
    return pd.read_csv("data/ocean_data.csv")


data = load_data()

# -----------------------------------------
# INTERACTIVE YEAR SELECTOR
# -----------------------------------------

st.header("🔎 Explore Ocean Data")

minimum_year = int(data["Year"].min())
maximum_year = int(data["Year"].max())

selected_years = st.slider(
    "Select a year range:",
    min_value=minimum_year,
    max_value=maximum_year,
    value=(minimum_year, maximum_year),
    step=1
)

filtered_data = data[
    (data["Year"] >= selected_years[0]) &
    (data["Year"] <= selected_years[1])
]

st.write(
    f"Showing data from {selected_years[0]} "
    f"to {selected_years[1]}."
)

# -----------------------------------------
# DISPLAY FILTERED DATASET
# -----------------------------------------

st.header("📊 Ocean Dataset")

st.dataframe(
    filtered_data,
    use_container_width=True
)

# -----------------------------------------
# SUMMARY STATISTICS
# -----------------------------------------

st.header("🌍 Ocean Data Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Average Ocean Temperature",
        f"{filtered_data['Ocean_Temperature_C'].mean():.2f} °C"
    )

with col2:
    st.metric(
        "Average Sea Level",
        f"{filtered_data['Sea_Level_mm'].mean():.2f} mm"
    )

with col3:
    st.metric(
        "Average Plastic Waste",
        f"{filtered_data['Plastic_Waste_Million_Tons'].mean():.2f} million tons"
    )

# -----------------------------------------
# OCEAN TEMPERATURE CHART
# -----------------------------------------

st.header("📈 Ocean Temperature Trends")

fig, ax = plt.subplots()

ax.plot(
    filtered_data["Year"],
    filtered_data["Ocean_Temperature_C"],
    marker="o"
)

ax.set_xlabel("Year")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Ocean Temperature Trends")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

# -----------------------------------------
# SEA LEVEL CHART
# -----------------------------------------

st.header("🌊 Sea Level Trends")

fig, ax = plt.subplots()

ax.plot(
    filtered_data["Year"],
    filtered_data["Sea_Level_mm"],
    marker="o"
)

ax.set_xlabel("Year")
ax.set_ylabel("Sea Level (mm)")
ax.set_title("Sea Level Changes")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

# -----------------------------------------
# PLASTIC WASTE CHART
# -----------------------------------------

st.header("♻️ Plastic Waste Trends")

fig, ax = plt.subplots()

ax.plot(
    filtered_data["Year"],
    filtered_data["Plastic_Waste_Million_Tons"],
    marker="o"
)

ax.set_xlabel("Year")
ax.set_ylabel("Plastic Waste (Million Tons)")
ax.set_title("Plastic Waste Changes")
ax.grid(True)

st.pyplot(fig)
plt.close(fig)

# -----------------------------------------
# AI OCEAN DATA ASSISTANT
# -----------------------------------------

st.header("🤖 Ask the Ocean Data Assistant")

st.write(
    "Ask questions about the selected dataset "
    "and receive AI-powered explanations."
)

question = st.text_area(
    "What would you like to know about the ocean data?",
    placeholder=(
        "Example: How did ocean temperature change "
        "during the selected years?"
    )
)

if st.button("Ask AI"):

    if not question.strip():
        st.warning("Please enter a question first.")

    else:
        try:
            client = genai.Client(
                api_key=st.secrets["GEMINI_API_KEY"]
            )

            dataset_context = filtered_data.to_string(index=False)

            prompt = f"""
            You are Ocean Data Assistant, an educational AI assistant.

            Use the following simulated ocean dataset to answer
            the user's question.

            Selected year range: {selected_years[0]} to {selected_years[1]}

            Dataset:
            {dataset_context}

            Instructions:
            - Only make claims supported by the provided dataset.
            - Explain results in simple, student-friendly language.
            - Clearly identify this as simulated sample data.
            - Do not present it as real-world ocean measurements.
            - If the dataset cannot answer the question, explain why.
            - Show calculations when they help explain an answer.
            - Only use the years included in the selected dataset.

            User question: {question}
            """

            with st.spinner(
                "Ocean Data Assistant is thinking..."
            ):

                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            st.subheader("💡 AI Response")

            if response.text:
                st.write(response.text)
            else:
                st.warning(
                    "The AI returned an empty response. "
                    "Please try again."
                )

        except Exception as e:
            error_message = str(e).upper()

            if "503" in error_message or "UNAVAILABLE" in error_message:
                st.warning(
                    "Sorry! The AI assistant is temporarily busy. "
                    "Please try again in a moment."
                )

            elif "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
                st.warning(
                    "The AI assistant has reached its temporary "
                    "request limit. Please wait and try again later."
                )

            elif "API_KEY_INVALID" in error_message or "API KEY NOT VALID" in error_message:
                st.error(
                    "The Gemini API key was not accepted. "
                    "Please check your private API key configuration."
                )

            elif "404" in error_message or "NOT_FOUND" in error_message:
                st.error(
                    "The selected Gemini model is currently unavailable. "
                    "Please check the model configuration."
                )

            else:
                st.error(
                    "Something went wrong while contacting the AI assistant. "
                    "Please try again."
                )