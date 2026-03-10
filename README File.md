# Monday.com Business Intelligence Agent

## Overview
This project builds an AI-powered Business Intelligence Agent that connects to Monday.com boards and provides insights about work orders and deals.

## Features
- Connects to Monday.com API
- Reads board data dynamically
- Handles missing or null values
- Calculates operational metrics
- Displays insights through a Streamlit interface

## Metrics Generated
- Total Projects
- Active Projects
- Completed Projects
- Stuck Projects

## Tech Stack
Python
Streamlit
Monday.com API

## Running the App

1. Install dependencies
pip install -r requirements.txt

2. Run the app
streamlit run app.py

3. Enter the Monday board ID to fetch insights