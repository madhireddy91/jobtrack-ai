#!/bin/bash
source .venv/bin/activate
trap "kill 0" EXIT
uvicorn app.main:app --reload &
streamlit run ui.py

# ./run.sh. command to start the both applications