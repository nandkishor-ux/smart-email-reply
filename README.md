# Smart Email Reply Model

An end-to-end NLP + Deep Learning pipeline that automatically analyzes incoming emails and generates smart, context-aware reply suggestions based on **intent classification** and **sentiment analysis**.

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
- **Deep Learning** — HuggingFace Transformers, DistilBERT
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
│   └── processed/                      # Processed CSVs (currently tracked)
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
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-blue?logo=linkedin)](https://www.linkedin.com/in/nandkishorkr)

---

##  License

This project is licensed under the MIT License.

## Data privacy

The inference app does not require the training email CSV files. Review the processed dataset for personal information and redistribution permissions before sharing or deploying; do not submit confidential email text to public demos. Generated replies are suggestions and should be reviewed before sending.
