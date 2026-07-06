# YouTube Clickbait Classifier

An elegant, interactive Streamlit web application that uses a machine learning logistic regression pipeline to analyze YouTube video titles and determine if they use deceptive clickbait tactics. It supports both retrieving video metadata directly via YouTube URLs and manual text entry.

The model is trained on a comprehensive dataset of headlines and evaluates structural patterns like punctuation, character length, capitalization ratios, listicle list-patterns, and standard clickbait buzzwords.

---

## Interface Preview

### Main Web Interface
The app features a custom glassmorphic dark user interface designed to feel modern and premium. Below is the main landing screen:

![App Main Interface](assets/interface.png)

---

## Classification Examples

### 1. Clickbait Detections (Examples)
When a title shows clickbait indicators (such as containing sensational buzzwords or high capitalizations), the classifier detects it and provides a detailed metrics breakdown:

**Clickbait Example 1 (URL Analysis):**
![Clickbait Detection 1](assets/clickbait.png)

**Clickbait Example 2 (Manual Title Analysis):**
![Clickbait Detection 2](assets/clickbait2.png)

### 2. Legitimate Title Detection
Titles that follow standard news reporting patterns and avoid exaggerated features are classified as Legitimate:

![Legitimate Title Detection](assets/legitimate.png)

---

## Project Architecture

The codebase is organized into modular files separating training, loading, and UI concerns:

```
YT-Clickbait-Classifier/
├── App/
│   ├── app.py             # Streamlit application (UI layouts, responsive rendering, and custom CSS)
│   ├── model_loader.py    # Isolated model loader (deserialization helpers and feature extraction)
│   └── clickbait_model.pkl# Pre-trained ML pipeline (Logistic Regression weights)
├── model_train_pipeline/
│   ├── pipeline.ipynb     # Jupyter Notebook detailing data analysis, pipeline construction, and training
│   └── clickbait_data.csv # CSV dataset of clickbait and legitimate headlines
├── assets/                # README visual assets and screenshots
│   ├── interface.png
│   ├── clickbait.png
│   ├── clickbait2.png
│   └── legitimate.png
└── requirements.txt       # Project python dependencies
```

---

## How the Model Works

The ML classification pipeline utilizes a **FeatureUnion** that combines two main processes:

1. **TF-IDF Vectorizer**: Converts the title words and phrases (ngrams from 1 to 2) into numerical values based on term importance, prioritizing unique words while ignoring stop words.
2. **Manual Feature Extraction**: Derives supplementary features that frequently identify clickbait headlines:
   * **ALL CAPS Ratio**: Evaluates the proportion of uppercase words in the title.
   * **Buzzwords Presence**: Matches the title against common clickbait triggers (*shocking*, *secret*, *you won't believe*, *gone wrong*, *this happens*, *reason why*, *will blow your mind*).
   * **Exclamation & Question Count**: Checks for excessive punctuation.
   * **Number Hook**: Checks if the title starts with a digit (typical for listicles).
   * **Title Length**: Flagging titles that are abnormally long (>70 chars) or abnormally short (<25 chars).

A **Logistic Regression** classifier is trained on these features with a regularization parameter ($C=0.5$) to prevent overfitting.

### Performance Metrics
* **Training Accuracy**: 95.29%
* **Testing Accuracy**: 93.44%
* **F1-Score**: 0.94 (Legitimate News) | 0.93 (Clickbait)

---

## Getting Started

### Prerequisites
Make sure you have python 3.10+ installed.

### Setup and Installation

1. **Clone the repository and navigate to the project root:**
   ```bash
   cd YT-Clickbait-Classifier
   ```

2. **Set up a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the Streamlit web application:**
   ```bash
   streamlit run App/app.py
   ```

The application will start hosting locally, and you can access it in your browser at `http://localhost:8501`.