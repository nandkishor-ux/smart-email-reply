# Current model behavior

This document describes the implementation in `app/app.py` as checked into the repository.

## Inference pipeline

| Stage | Current implementation | What it does not claim |
|---|---|---|
| Intent | Ordered keyword matching in `detect_intent()` | No trained seven-class intent classifier |
| Sentiment | Pretrained `distilbert-base-uncased-finetuned-sst-2-english` Transformers pipeline | No project-specific DistilBERT fine-tuning is performed by the app |
| Reply | Fixed templates selected by (intent, sentiment) | No LLM or free-form neural text generation |

The keyword matcher returns the first intent whose keyword appears in the lowercased email; if none matches, it returns `general`. This is deterministic but can be sensitive to keyword ordering, substring matches, and ambiguous messages.

The sentiment pipeline is pretrained for positive/negative sentiment. It is loaded through Streamlit's resource cache and receives a truncated input string. It should not be described as a seven-class email-intent model.

The reply function chooses three stored strings (short, formal, detailed) for each supported intent/sentiment pair. These suggestions are templates and may contain promises or timelines that are not appropriate for every organization. Review and edit every draft before sending.

## Dataset and notebooks

The README describes an Enron email dataset workflow and staged notebooks. Those artifacts are not the same thing as the app's runtime classifier. Any future resume or project description should distinguish:
- data loading and preprocessing performed in notebooks;
- any model training actually performed and saved;
- models loaded by the deployed app at inference time.

Do not claim a fine-tuned intent model unless a reproducible training notebook/script, saved model artifact, and evaluation results are committed and the app loads that artifact.

## Recommended engineering next steps

1. Replace substring matching with a tested tokenizer/rule baseline or a trained classifier; document the chosen approach.
2. Add a labelled, held-out email-intent test set and report per-class precision, recall, F1, and confusion matrix.
3. Compare the rule baseline with a trained model before claiming improvement.
4. Add tests for ambiguous messages, overlapping keywords, empty input, and fallback to `general`.
5. Make templates configurable and remove unsupported operational promises (for example, guaranteed resolution timelines).
6. Add a privacy notice and avoid storing or logging pasted email content unless the user has explicitly opted in.

## Safe project summary

A precise current description is:

> A Streamlit email-reply assistant using rule-based intent detection, pretrained DistilBERT positive/negative sentiment analysis, and template-based short, formal, and detailed reply suggestions.

This statement describes the checked-in app without implying that the intent classifier or reply generator is a fine-tuned neural model.
