# 📧 Email/SMS Spam Classifier

A machine learning project that classifies emails and SMS messages as spam or legitimate using natural language processing and Naive Bayes classification.

## Overview

This project demonstrates a complete machine learning pipeline:
- **Data Analysis**: Exploratory data analysis of 5,572 real messages
- **Text Processing**: NLTK-based preprocessing with tokenization, stemming, and stopword removal
- **Model Training**: Comparison of multiple ML algorithms with TF-IDF vectorization
- **Web Deployment**: Interactive Streamlit dashboard for real-time spam detection

## Quick Start

1. **Install Dependencies** - Run pip install with requirements.txt

2. **Download NLTK Data** - Execute the NLTK download commands for punkt and stopwords

3. **Generate Model** - Run the Jupyter notebook to train and serialize the model, which creates `spam_model.pkl`

4. **Launch Web App** - Run the Streamlit app and open it in your browser at localhost:8501

See [QUICKSTART.md](QUICKSTART.md) for detailed setup instructions with all commands.

## Features

- ✅ 97% accuracy spam detection
- 🎯 Real-time classification via web interface
- 📊 Comprehensive data exploration and visualization
- 🔤 Advanced text preprocessing pipeline
- 🤖 Multiple ML models comparison
- 💾 Production-ready serialized model

## Project Structure

```
.
├── project.ipynb          # Full analysis & model training
├── spam_model.pkl         # Trained model (generated)
├── app.py                 # Streamlit web application
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── QUICKSTART.md         # Detailed setup guide
```

## Usage Examples

**Via Streamlit App** - Enter any email or SMS message, click "Predict", and get instant spam/ham classification with confidence score.

**Via Python** - Load the trained model from pickle and make predictions programmatically on new messages.

## Technologies

- **Python** | **Pandas** | **NumPy** | **Scikit-learn** | **NLTK**
- **Matplotlib** | **Streamlit** | **XGBoost** | **Jupyter**

## Dataset

- **5,572** real SMS/Email messages
- **87%** ham (legitimate) | **13%** spam
- Preprocessed and cleaned

## Model Performance

| Metric | Score |
|--------|-------|
| Accuracy | 97% |
| Precision | 96% |
| Recall | 99% |

Algorithm: **Multinomial Naive Bayes** + **TF-IDF Vectorizer**

## File Descriptions

| File | Purpose |
|------|---------|
| `project.ipynb` | Complete analysis notebook with all steps |
| `app.py` | Streamlit web app for predictions |
| `spam_model.pkl` | Trained & serialized model |
| `QUICKSTART.md` | Detailed setup instructions |

## Troubleshooting

**Model not found?** → Run the Jupyter notebook completely to generate `spam_model.pkl`

**NLTK data missing?** → Run the NLTK download commands in Quick Start

**Port already in use?** → Run `streamlit run app.py --server.port 8502`

For more details, see [QUICKSTART.md](QUICKSTART.md)

## License

Open source - Educational purposes

---

**Last Updated**: February 2026 | **Version**: 1.0 | **Status**: ✅ Production Ready
