# 🚀 Quick Start Guide

## Prerequisites
- Python 3.8+
- pip or conda installed
- ~500MB free disk space

## Step 1: Install Dependencies

### Option A: Using pip
```bash
pip install -r requirements.txt
```

### Option B: Using conda
```bash
conda create -n spam-classifier python=3.9
conda activate spam-classifier
pip install -r requirements.txt
```

## Step 2: Download NLTK Data

Open Python terminal and run:
```python
import nltk
nltk.download('punkt_tab')
nltk.download('stopwords')
```

Or simply run the Jupyter notebook once - it will automatically download the required data.

## Step 3: Generate the Model

Run the Jupyter notebook to train and serialize the model:

### Using Jupyter Notebook
```bash
jupyter notebook project.ipynb
```
Execute all cells to generate `spam_model.pkl`

### Using JupyterLab
```bash
jupyter lab project.ipynb
```

### Using VS Code
1. Install Python extension
2. Select Python kernel
3. Restart notebook if needed
4. Run all cells (Ctrl+Shift+Enter or Cmd+Shift+Enter)

**Note**: The last cell will create `spam_model.pkl` - this is required for the Streamlit app.

## Step 4: Run the Streamlit App

```bash
streamlit run app.py
```

The app will automatically open at: `http://localhost:8501`

## Testing the App

Try these example messages:

**Spam Examples:**
- "Click here to win free money! Limited offer!"
- "Congratulations! You've won a prize. Verify your account now."
- "URGENT: Update your banking details immediately."

**Ham Examples:**
- "Hey, how are you doing? Let's catch up soon!"
- "Meeting at 3 PM in the conference room."
- "Thanks for your help with the project."

## Troubleshooting

### Error: "spam_model.pkl not found"
**Solution**: Run the Jupyter notebook completely to generate the model file.

### Error: "NLTK data not found"
**Solution**: Run the NLTK download commands mentioned above.

### Error: "Streamlit command not found"
**Solution**: 
```bash
pip install streamlit
# or
pip install -r requirements.txt
```

### Error: "Port 8501 already in use"
**Solution**:
```bash
streamlit run app.py --server.port 8502
```

### Model takes long to load on first run
**Solution**: This is normal for Streamlit. The model loads from disk only on first run, then stays in memory.

## Project Files

| File | Purpose |
|------|---------|
| `project.ipynb` | Main Jupyter notebook with full analysis and training |
| `spam_model.pkl` | Trained model (generated after notebook) |
| `app.py` | Streamlit web application |
| `README.md` | Comprehensive project documentation |
| `requirements.txt` | Python dependencies |
| `QUICKSTART.md` | This file |

## Next Steps

1. ✅ Install dependencies
2. ✅ Download NLTK data
3. ✅ Run the notebook
4. ✅ Launch the Streamlit app
5. ✅ Test with sample messages
6. ✅ Deploy (optional)

## Deploy to Cloud (Optional)

### Deploy on Streamlit Cloud (Recommended)
1. Push code to GitHub
2. Go to https://share.streamlit.io/
3. Connect GitHub account
4. Deploy directly from repo

### Deploy on Heroku
1. Create Procfile:
   ```
   web: streamlit run app.py --logger.level=error
   ```
2. Push to Heroku: `git push heroku main`

### Deploy on AWS/Google Cloud
See deployment documentation in README.md

## Performance Tips

- On **first run**: Model takes 2-3 seconds to load
- On **subsequent runs**: Predictions are nearly instant
- **Optimal input**: 5-100 words per message
- **Language**: English language messages

## Model Accuracy

Based on the training data:
- **Overall Accuracy**: ~97%
- **Spam Detection Precision**: ~96%
- **Ham Detection Recall**: ~99%

## Need Help?

1. Check the main README.md for detailed documentation
2. Review the Jupyter notebook for code explanations
3. Check Streamlit documentation: https://docs.streamlit.io/
4. Review scikit-learn documentation: https://scikit-learn.org/

## Development Notes

### To modify the model:
1. Edit the Jupyter notebook
2. Change algorithm or hyperparameters
3. Re-run all cells
4. New `spam_model.pkl` will be generated
5. Streamlit app automatically uses the new model

### To customize the UI:
1. Edit `app.py`
2. Changes are reflected immediately in Streamlit (with Ctrl+S refresh)

---

**Last Updated**: February 2026

**Status**: ✅ Ready for Production
