# Voice-Based Concept Understanding Analyser (VBCUA)

## Project Overview

The Voice-Based Concept Understanding Analyser (VBCUA) is an AI-powered educational application that evaluates a student's spoken explanation of a concept.

The system converts speech into text using OpenAI Whisper, compares the explanation with a reference concept using Sentence-BERT, extracts audio features using Librosa, and displays the conceptual similarity through a Streamlit web application.

---

## Objectives

- Convert spoken explanations into text.
- Evaluate conceptual understanding using semantic similarity.
- Extract important audio features.
- Provide an interactive web interface.
- Assist teachers in assessing students' conceptual knowledge.

---

## Technologies Used

- Python 3.12
- Streamlit
- OpenAI Whisper
- Sentence-Transformers
- Librosa
- NumPy
- SoundFile
- ReportLab
- Matplotlib

---

## Project Structure

```
VBCUA/
│
├── app.py
├── requirements.txt
├── README.md
│
├── audio/
├── reports/
├── transcriptions/
├── reference_concepts/
│
├── utils/
│   ├── file_handler.py
│   ├── transcriber.py
│   ├── semantic.py
│   ├── audio_features.py
│   └── report.py
│
└── models/
```

---

## Features

- Upload audio files
- Speech-to-text transcription
- Semantic similarity analysis
- Audio feature extraction
- Interactive Streamlit interface
- AI-powered concept evaluation

---

## Installation

### Step 1

Clone the repository

```bash
git clone https://github.com/yourusername/VBCUA.git
```

### Step 2

Navigate to the project folder

```bash
cd VBCUA
```

### Step 3

Create a virtual environment

Windows

```bash
python -m venv venv
```

### Step 4

Activate the environment

Windows

```bash
venv\Scripts\activate
```

### Step 5

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Run the Streamlit application

```bash
streamlit run app.py
```

The application opens in your browser at

```
http://localhost:8501
```

---

## Workflow

1. Upload an audio file.
2. Save the uploaded audio.
3. Convert speech into text using Whisper.
4. Enter the reference concept.
5. Compute semantic similarity.
6. Extract audio features.
7. Display transcript and similarity score.

---

## Modules

### app.py

Main Streamlit application.

### transcriber.py

Converts speech into text using Whisper.

### semantic.py

Calculates semantic similarity using Sentence-BERT.

### audio_features.py

Extracts duration, RMS energy, and Zero Crossing Rate.

### file_handler.py

Stores uploaded audio files.

### report.py

Generates PDF reports.

---

## Sample Output

- Transcript
- Audio Features
- Semantic Similarity Score

Example

```
Transcript:
Machine Learning is a branch of Artificial Intelligence...

Semantic Similarity:
89.55%

Audio Features:
Duration : 25.28 seconds
RMS : 0.0305
Zero Crossing Rate : 0.0646
```

---

## Applications

- Educational assessment
- Online learning platforms
- Viva examinations
- Oral concept evaluation
- AI-assisted student assessment

---

## Future Enhancements

- Fluency analysis
- Speaker identification
- Emotion detection
- Multi-language support
- Real-time speech assessment

---

## Conclusion

The Voice-Based Concept Understanding Analyser successfully evaluates spoken conceptual explanations using Artificial Intelligence and Natural Language Processing. It provides an efficient and automated method for assessing conceptual understanding.

---

## Author

Name:
_____________________

Institution:
_____________________

Year:
2026
