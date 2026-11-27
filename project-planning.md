

# Project Planning Document — Ocean Data Assistant

## 1. Problem Statement

Ocean-related data can be difficult for users to explore and understand without a clear presentation. Ocean Data Assistant provides a simple interface for viewing a simulated ocean dataset, reviewing summary information and visualizations, and asking questions about the data through an AI assistant.

## 2. Project Objectives

- Develop a practical application using AI-assisted software development tools.
- Present simulated ocean data in an accessible format.
- Provide summary metrics and visualizations to help users explore the dataset.
- Allow users to ask questions about the dataset using an AI assistant.
- Document the development process, requirements, and use of AI tools.

## 3. Functional Requirements

- Load the project’s ocean dataset.
- Display summary metrics for ocean temperature, sea level, and plastic waste.
- Display visualizations for ocean temperature, sea level, and plastic waste over time.
- Accept user questions about the dataset.
- Display AI-generated responses based on the dataset.
- Identify the dataset as simulated.

## 4. System Features

- **Data dashboard:** Displays summary information about ocean temperature, sea level, and plastic waste.
- **Data visualization:** Presents ocean temperature, sea level, and plastic waste trends over time.
- **AI assistant:** Responds to user questions using information from the selected dataset.
- **Data context:** Makes clear that the dataset is simulated and does not represent real-world ocean measurements.

## 5. Software Design

The application is built with Streamlit. The main Python application loads the dataset, prepares information for display, and provides the dashboard and AI question-and-answer interface. The dataset is stored in the project’s `data` folder. Required Python packages are listed in `requirements.txt`, and the Gemini API key is configured separately from the source code.

## 6. Technology Stack

- Python
- Streamlit
- Pandas
- Matplotlib
- Google Gen AI SDK
- Gemini 3.5 Flash Lite
- Git and GitHub

## 7. Development Timeline

| Phase | Work |
|---|---|
| 1. Planning | Identify the problem, objectives, scope, and requirements. |
| 2. Setup | Create the project structure and configure the development environment. |
| 3. Implementation | Develop the data dashboard, visualizations, and AI assistant. |
| 4. Testing and debugging | Run the application, check its features, and address issues. |
| 5. Documentation | Prepare the README, requirements specification, planning document, and AI Usage Log. |
| 6. Final review | Verify the application, repository, screenshots, and submission materials. |
