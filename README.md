# Smart Email Reply Model

A Streamlit email assistant that combines **keyword-based intent detection**, a **pretrained DistilBERT sentiment pipeline**, and **template-based reply suggestions**. It provides three draft styles (short, formal, and detailed); it does not currently fine-tune a DistilBERT intent classifier or generate free-form replies with an LLM.

---

##  Live Demo

 **[Try it here](https://huggingface.co/spaces/nandkishor-ux/smart-email-reply)**

---

##  Features

-  **Intent Detection** — Identifies email intent (Meeting Request, Complaint, Appreciation, Apology, etc.)
-  **Sentiment Analysis** — Detects email tone (Positive / Negative) using DistilBERT
-  **3 Reply Styles** — Generates Short, Formal, and Detailed reply suggestions
-  **Real-time** — Instant reply generation on any email input
-  **Deployed** — Live on Hugging Face Spaces

---

##  Pipeline

```
Raw Email Input
      ↓
NLP Preprocessing (NLTK)
      ↓
Intent Classification (Rule Based - 7 Intents)
      ↓
Sentiment Analysis (DistilBERT)
      ↓
Template Based Reply Generation
      ↓
Streamlit Web App (Deployed on Hugging Face)
```

---

## What the current implementation actually does

The checked-in `app/app.py` is the source of truth for runtime behavior:

1. **Intent detection:** a deterministic, ordered keyword matcher maps the email to one of seven intent labels (or `general`). It is not a trained 7-class DistilBERT classifier.
2. **Sentiment analysis:** Hugging Face Transformers loads the pretrained `distilbert-base-uncased-finetuned-sst-2-english` sentiment pipeline. The app passes a truncated email string to the pipeline; this model predicts positive/negative sentiment.
3. **Reply generation:** the app selects from predefined templates based on the intent/sentiment pair. The three outputs are variations of those templates, not model-generated text.

The notebooks and dataset workflow are separate from this live inference path. Dataset loading or preprocessing does not, by itself, mean the deployed app uses a fine-tuned intent model. See [docs/model-behavior.md](docs/model-behavior.md) for the implementation boundary and suggested next steps.

##  Stages

| Stage | Description | Tech Used |
|-------|-------------|-----------|
| Stage 1 | Data Collection & Loading | Pandas, Python |
| Stage 2 | NLP Preprocessing | NLTK, Regex |
| Stage 3 | Intent Classification | Rule Based (7 intents) |
| Stage 4 | Sentiment Analysis | DistilBERT (HuggingFace) |
| Stage 5 | Reply Generation | Template Based |
| Stage 6 | Deployment | Streamlit + Hugging Face Spaces |

---

##  Dataset

- **Enron Email Dataset** (Kaggle)
- 30,000 raw emails loaded
- ~8,000 clean emails after preprocessing

---

##  Tech Stack

- **Language** — Python 3.12
- **NLP** — NLTK, Regex
- **Pretrained sentiment model** — Hugging Face Transformers, DistilBERT (SST-2)
- **Web App** — Streamlit
- **Deployment** — Hugging Face Spaces
- **Dataset** — Enron Email Dataset (Kaggle)

---

##  Project Structure

```
smart_email_reply/
├── app/
│   └── app.py                          # Streamlit web app
├── data/
│   ├── raw/                            # Raw dataset (not tracked)
│   └── processed/                      # Processed CSVs (not tracked)
├── src/
│   ├── stage1_from_csv.ipynb           # Data loading & cleaning
│   ├── stage2_preprocessing.ipynb      # NLP preprocessing
│   ├── stage3_intent_classification.ipynb  # Intent classification
│   ├── stage4_sentiment_analysis.ipynb # Sentiment analysis
│   └── stage5_reply_generation.ipynb   # Reply generation
├── .gitignore
├── requirements.txt
└── README.md
```

---

##  Setup & Run Locally

**1. Clone the repo**
```bash
git clone https://github.com/nandkishor-ux/smart-email-reply.git
cd smart-email-reply
```

**2. Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate     # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Download dataset**
- Go to [Enron Email Dataset](https://www.kaggle.com/datasets/wcukierski/enron-email-dataset)
- Download `emails.csv` and place it in `data/raw/`

**5. Run notebooks in order**
```
src/stage1_from_csv.ipynb
src/stage2_preprocessing.ipynb
src/stage3_intent_classification.ipynb
src/stage4_sentiment_analysis.ipynb
src/stage5_reply_generation.ipynb
```

**6. Run the app**
```bash
streamlit run app/app.py
```

---

##  Supported Intents

| Intent | Example Keywords |
|--------|-----------------|
| Meeting Request | meet, schedule, call, discuss |
| Complaint | issue, problem, error, urgent |
| Appreciation | thank, grateful, excellent |
| Apology | sorry, apologize, regret |
| Information Request | please, could, provide, share |
| Greeting | hello, hi, good morning |
| Farewell | goodbye, take care, regards |

---

##  Author

**Nand Kishor Kumar**  
B.Tech CSE (AI/ML) — IILM University, Greater Noida  
[![GitHub](https://img.shields.io/badge/GitHub-nandkishor--ux-black?logo=github)](https://github.com/nandkishor-ux)  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/nandkishor-ux)

---

##  License

This project is licensed under the MIT License.
