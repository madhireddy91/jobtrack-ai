# jobtrack-ai

## Run locally

Terminal 1 (backend):

```
cd ~/jobtrack-ai
source .venv/bin/activate
uvicorn app.main:app --reload
```

Terminal 2 (UI):

```
cd ~/jobtrack-ai
source .venv/bin/activate
streamlit run ui.py
```

Open http://localhost:8501
