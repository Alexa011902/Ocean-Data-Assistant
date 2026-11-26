

# Requirements Specification — Ocean Data Assistant

## 1. Project Scope

Ocean Data Assistant is a Streamlit application for exploring a simulated ocean dataset and asking questions about its information through an AI assistant.

The project includes displaying dataset summaries and visualizations, and providing AI-generated explanations based on the dataset.

The application is intended for educational and demonstration purposes. It does not provide real-time ocean monitoring or verified scientific measurements.

## 2. Functional Requirements

- **FR-1:** The application shall load the ocean dataset from the project’s data folder.
- **FR-2:** The application shall display summary metrics for the dataset.
- **FR-3:** The application shall display an ocean temperature visualization for the available years.
- **FR-4:** The application shall allow users to submit questions about the dataset to the AI assistant.
- **FR-5:** The application shall present the AI assistant’s response to the user.
- **FR-6:** The application shall identify the dataset as simulated.

## 3. Non-Functional Requirements

- **NFR-1 — Usability:** The application shall provide a straightforward interface that users can navigate.
- **NFR-2 — Maintainability:** The source code and project files shall be organized so they can be updated.
- **NFR-3 — Reliability:** The application shall display its available data and features when the required files and dependencies are present.
- **NFR-4 — Security:** API credentials shall be stored outside the source code and shall not be published in the repository.
- **NFR-5 — Compatibility:** The application shall run in a Python environment with the required packages installed.

## 4. Assumptions

- The project’s ocean dataset is simulated rather than collected from real-world monitoring.
- Users have Python installed and can install the project’s dependencies.
- The AI question-and-answer feature requires a valid Gemini API key.
- Users have access to the project files, including the dataset.

## 5. Project Limitations

- The application’s analysis is limited to the data included with the project.
- AI responses may require review and should not be treated as authoritative scientific conclusions.
- The application does not provide live ocean data.
