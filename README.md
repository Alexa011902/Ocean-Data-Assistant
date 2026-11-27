
# Ocean Data Assistant

## Project Overview

Ocean Data Assistant is a Streamlit application that explores a simulated ocean dataset and allows users to ask questions about the data using an AI assistant. The dashboard presents ocean-related measurements and visualizations, while the AI component provides student-friendly explanations based on the dataset.

The project was developed for COSC 4272 as an example of using AI-assisted software development to build a practical application.

## Features

- Loads and displays the ocean dataset from `data/ocean_data.csv`.
- Displays summary metrics for average temperature, sea level, and plastic waste.
- Visualizes ocean temperature, sea level, and plastic waste trends from 2019 to 2025.
- Provides an AI question-and-answer feature using Google Gemini.
- Grounds AI responses in the simulated dataset and identifies the data as simulated.

## Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- Google Gen AI SDK
- Gemini 3.5 Flash Lite

## Installation Instructions

1. Clone or download the project repository.
2. Open a terminal in the `Ocean-Data-Assistant` project folder.
3. Create a virtual environment:

   ```bash
   python3 -m venv .venv
   ```

4. Activate the virtual environment.

   **macOS/Linux:**

   ```bash
   source .venv/bin/activate
   ```

   **Windows:**

   ```bash
   .venv\Scripts\activate
   ```

5. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Configure the Google Gemini API key in Streamlit secrets. Create or edit `.streamlit/secrets.toml` and add:

   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```

   Replace the placeholder with your own API key. Do not share or upload your API key.

## Usage Guide

1. Activate the project's virtual environment.
2. Make sure the required packages are installed and the Gemini API key is configured.
3. From the project folder, start the application:

   ```bash
   streamlit run app.py
   ```

4. Open the local address shown in the terminal.
5. Explore the dataset, review the summary metrics and charts, and use the AI question-and-answer feature to ask questions about the simulated ocean data.

## Screenshots

### 1. Main Dashboard

![Screenshot 1: Main Dashboard](screenshots/01-main-dashboard.png)

### 2. Ocean Data Summary

![Screenshot 2: Ocean Data Summary](screenshots/02-ocean-data-summary.png)

### 3. Ocean Temperature Trends

![Screenshot 3: Ocean Temperature Trends](screenshots/03-ocean-temperature-trends.png)

### 4. Plastic Waste Changes

![Screenshot 4: Plastic Waste Changes](screenshots/04-plastic-waste-changes.png)

### 5. Sea Level Changes

![Screenshot 5: Sea Level Changes](screenshots/05-sea-level-changes.png)

### 6. AI Assistant Response

![Screenshot 6: AI Assistant Response](screenshots/06-ai-response.png)

## Future Enhancements

- Add more ocean-related data and visualizations.
- Add additional ocean-related datasets for users to explore.
- Improve the AI assistant’s ability to explain trends in the dataset.

## Project Structure

```text
Ocean-Data-Assistant/
├── .streamlit/
├── data/
│   └── ocean_data.csv
├── screenshots/
│   ├── 01-main-dashboard.png
│   ├── 02-ocean-data-summary.png
│   ├── 03-ocean-temperature-trends.png
│   ├── 04-plastic-waste-changes.png
│   ├── 05-sea-level-changes.png
│   └── 06-ai-response.png
├── .gitignore
├── ai-usage-log.md
├── app.py
├── project-planning.md
├── README.md
├── requirements.md
└── requirements.txt
```
