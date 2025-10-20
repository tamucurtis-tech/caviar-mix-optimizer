
import math
import streamlit as st

st.set_page_config(page_title="Caviar Tin Mix Optimizer", page_icon="🥂", layout="centered")

st.title("Caviar Tin Mix Optimizer 🥂")
st.write("Get the cheapest mix of tin sizes that meets your required grams. No Solver needed.")

with st.expander("How this works", expanded=False):
    st.markdown(
        "- We compute grams required from guests × tastings × grams-per-tasting.\n"
        "- We search across combinations of 250 g and 8 oz tins, then compute the exact 7 oz tins needed to cover the remainder.\n"
        "- We pick the **lowest total cost**, then break ties by **lowest overage**, then **fewest total tins**."
    )

st.subheader("Event Inputs")
col1, col2, col3 = st.columns(3)
with col1:
    guests = st.number_input("Guests", min_value=1, value=90, step=1)
with col2:
    grams_per_tasting = st.number_input("Grams per Tasting", min_value=1.0, value=3.0, step=0.5)
with col3:
    tastings_per_guest_1h = st.number_input("Tastings per Guest (1 hour)", min_value=0.5, value=2.0, step=0.25)

tastings_per_guest_2h = st.number_input("Tastings per Guest (2 hours)", min_value=0.5, value=2.75, step=0.25)

st.subheader("Tin Sizes & Prices")
c1, c2, c3 = st.columns(3)
with c1:
    grams_250 = st.number_input("250 g - grams", min_value=1, value=250, step=1)
    price_250 = st.number_input("250 g - price ($)", min_value=0.0, value=345.0, step=1.0)
with c2:
    grams_8 = st.number_input("8 oz - grams", min_value=1, value=227, step=1)
    price_8 = st.number_input("8 oz - price ($)", min_value=0.0, value=312.0, step=1.0)
with c3:
    grams_7 = st.number_input("7 oz - grams", min_value=1, value=198, step=1)
    price_7 = st.number_input("7 oz - price ($)", min_value=0.0, value=273.0, step=1.0)

def grams_required(guests, tastings, g_per_taste):
    return math.ceil(guests * tastings * g_per_taste)

def optimize_mix(req_g, grams_250, price_250, grams_8, price_8, grams_7, price_7):
    # Upper bounds to search
    max_250 = math.ceil(req_g / grams_250) + 5
    max_8 = math.ceil(req_g / grams_8) + 5

    best = None  # (cost, overage, total_tins, x250, x8, x7, purchased_g)
    for x250 in range(max_250 + 1):
        grams_from_250 = x250 * grams_250
        # If already exceeds, we can compute x8=0 direct
        for x8 in range(max_8 + 1):
            grams_from_8 = x8 * grams_8
            grams_so_far = grams_from_250 + grams_from_8
            if grams_so_far >= req_g:
                x7 = 0
                purchased = grams_so_far
            else:
                need = req_g - grams_so_far
                x7 = math.ceil(need / grams_7)
                purchased = grams_so_far + x7 * grams_7
            cost = x250 * price_250 + x8 * price_8 + x7 * price_7
            over = purchased - req_g
            total_tins = x250 + x8 + x7
            key = (cost, over, total_tins)
            if (best is None) or (key < best[:3]):
                best = (cost, over, total_tins, x250, x8, x7, purchased)
    return {
        "required_g": req_g,
        "x250": best[3], "x8": best[4], "x7": best[5],
        "purchased_g": best[6],
        "overage_g": best[1],
        "total_cost": best[0],
        "total_tins": best[2],
    }

st.markdown("---")
st.subheader("Results")

req_1h = grams_required(guests, tastings_per_guest_1h, grams_per_tasting)
req_2h = grams_required(guests, tastings_per_guest_2h, grams_per_tasting)

res_1h = optimize_mix(req_1h, grams_250, price_250, grams_8, price_8, grams_7, price_7)
res_2h = optimize_mix(req_2h, grams_250, price_250, grams_8, price_8, grams_7, price_7)

def render_block(title, res):
    st.write(f"### {title}")
    st.write(f"**Required grams:** {res['required_g']:,}")
    st.write(f"**Optimal mix:** {res['x250']} × 250 g, {res['x8']} × 8 oz, {res['x7']} × 7 oz")
    st.write(f"**Total grams purchased:** {res['purchased_g']:,}  \n"
             f"**Overage:** {res['overage_g']:,} g  \n"
             f"**Total tins:** {res['total_tins']}  \n"
             f"**Total cost:** ${res['total_cost']:,.2f}  \n"
             f"**Cost per guest:** ${res['total_cost']/guests:,.2f}")
    st.markdown("---")

render_block("One-Hour Event", res_1h)
render_block("Two-Hour Event", res_2h)

# Optional: download a CSV of the results
import pandas as pd
df = pd.DataFrame([
    {"Scenario":"1 hour", **res_1h},
    {"Scenario":"2 hours", **res_2h},
])
st.download_button("Download results as CSV", data=df.to_csv(index=False), file_name="caviar_mix_results.csv")
