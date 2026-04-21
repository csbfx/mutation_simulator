# DNA Mutation Simulator with ML Explainability

## Overview

This project is an interactive bioinformatics teaching tool that simulates how DNA mutations affect protein sequences and demonstrates how machine learning models can be used to analyze these changes.

Users can introduce a point mutation into a DNA sequence and instantly observe its impact, along with a simplified explanation of how ML models interpret the result.

---

## Features

* Input and mutate DNA sequences
* Translate DNA → amino acids
* Detect protein-level changes
* Classify mutation impact (harmful vs harmless)
* Confidence score visualization
* ML explanation (CNN-based pattern recognition)

---

## Educational Goal

This tool is designed to help students understand:

* How point mutations affect proteins
* How sequence patterns matter in biology
* How machine learning models (e.g., CNNs) analyze biological data

---

## How to Run

1. Install dependencies:

```
pip install streamlit
```

2. Run the app:

```
python3 -m streamlit run app.py
```

3. Open the link shown in your terminal (usually http://localhost:8501)

---

## Deploy (Streamlit Community Cloud)

1. Push this project to GitHub (if not already there).
2. Go to [https://share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**.
4. Select your repository and branch.
5. Set **Main file path** to `app.py`.
6. Click **Deploy**.

Streamlit Cloud will automatically install dependencies from `requirements.txt`.

---

## Disclaimer

This is an **educational simulation** and not a real biological or clinical prediction tool.

---

## Project Structure

```
app.py                # Streamlit app (main interface)
HelixAI.ipynb        # Development notebook (optional)
```

---

## Hackathon Context

Built for the SJSU Bioinformatics Hackathon under Track 2:
**Machine Learning Concepts in Bioinformatics**

Focus: Visualization and explainability of ML models applied to DNA mutations.

---

## Team

**HelixAI**
* Aleksandra Szymula
* Pearl Shah
* Ira Deokule

