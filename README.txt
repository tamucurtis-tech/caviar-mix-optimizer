
Caviar Tin Mix Optimizer - Streamlit App

Quick start:
1) Create & activate a virtual environment (optional but recommended).
2) Install dependencies:    pip install -r requirements.txt
3) Run the app:             streamlit run caviar_mix_app.py

What it does:
- Calculates grams required (guests × tastings × grams per tasting).
- Finds the lowest-cost combination of 250 g, 8 oz, and 7 oz tins that meets or exceeds the requirement.
- Tie-breakers: lowest overage, then fewest total tins.

Defaults:
- Guests: 90
- Grams per tasting: 3
- Tastings per guest: 1h = 2.0, 2h = 2.75
- Tin sizes & prices: 250 g @ $345, 8 oz (227 g) @ $312, 7 oz (198 g) @ $273
