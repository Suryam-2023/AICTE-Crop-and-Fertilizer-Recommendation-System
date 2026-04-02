"""
utils.py - Helper functions and crop guidance logic
AI-Based Crop & Fertilizer Recommendation System
"""

# ─────────────────────────────────────────────
# Fertilizer recommendations per crop
# ─────────────────────────────────────────────
FERTILIZER_MAP = {
    "rice":        "Urea + DAP (Di-Ammonium Phosphate)",
    "maize":       "NPK 20-20-0 + Urea top-dressing",
    "chickpea":    "Single Super Phosphate (SSP) + Rhizobium inoculant",
    "kidneybeans": "DAP + Muriate of Potash (MOP)",
    "pigeonpeas":  "SSP + Zinc Sulphate",
    "mothbeans":   "SSP + low-dose Urea",
    "mungbean":    "DAP + Rhizobium bio-fertilizer",
    "blackgram":   "SSP + Urea (minimal N)",
    "lentil":      "SSP + Rhizobium inoculant",
    "pomegranate": "NPK 19-19-19 + organic compost",
    "banana":      "NPK 13-0-46 (high K) + Urea",
    "mango":       "NPK 12-32-16 + micronutrient mix",
    "grapes":      "NPK 0-52-34 + Calcium Nitrate",
    "watermelon":  "NPK 20-20-20 + foliar Boron",
    "muskmelon":   "NPK 19-19-19 + Calcium Nitrate",
    "apple":       "NPK 12-32-16 + Borax",
    "orange":      "Urea + Zinc Sulphate + MOP",
    "papaya":      "Urea + SSP + MOP (equal split)",
    "coconut":     "NPK 13-0-46 + Magnesium Sulphate",
    "cotton":      "Urea + DAP + MOP (split doses)",
    "jute":        "Urea + SSP",
    "coffee":      "NPK 17-17-17 + organic mulch",
}

# ─────────────────────────────────────────────
# Detailed next-step guidance per crop
# ─────────────────────────────────────────────
CROP_GUIDANCE = {
    "rice": {
        "watering":    "Keep fields flooded (5–10 cm water depth) during vegetative stage; drain 10 days before harvest.",
        "fertilizer":  "Apply 1/3 N as basal, 1/3 at tillering, 1/3 at panicle initiation. Full P & K as basal.",
        "duration":    "90–120 days depending on variety.",
        "care_tips":   "Control weeds in the first 30 days. Watch for blast disease and stem borer. Maintain standing water.",
        "climate":     "Tropical & subtropical; thrives at 22–30 °C with high humidity and 150–200 cm annual rainfall.",
    },
    "maize": {
        "watering":    "Irrigate every 8–10 days; critical at knee-high, tasseling, and silking stages.",
        "fertilizer":  "Apply DAP at sowing; split Urea — 50% at 25 days, 50% at 45 days.",
        "duration":    "80–100 days.",
        "care_tips":   "Thin seedlings to 20 cm spacing. Control fall armyworm early. Avoid waterlogging.",
        "climate":     "Warm temperate to tropical; optimal 18–27 °C, 600–900 mm rainfall.",
    },
    "chickpea": {
        "watering":    "Rainfed crop; 1–2 protective irrigations at flowering and pod-fill if dry.",
        "fertilizer":  "Apply SSP at sowing; Rhizobium seed treatment replaces most N needs.",
        "duration":    "90–110 days.",
        "care_tips":   "Avoid excess moisture — fungal wilt is the main threat. Use resistant varieties in wilt-prone soils.",
        "climate":     "Semi-arid; 18–26 °C, cool nights preferred at podding. 400–600 mm rainfall.",
    },
    "kidneybeans": {
        "watering":    "Irrigate every 6–8 days; avoid waterlogging at any stage.",
        "fertilizer":  "Basal DAP + MOP; top-dress with minimal Urea at vegetative stage.",
        "duration":    "85–100 days.",
        "care_tips":   "Stake climbing varieties. Scout for bean fly and aphids. Rotate crops annually.",
        "climate":     "Temperate; 16–24 °C, 600–1500 mm rainfall, well-drained loam soils.",
    },
    "pigeonpeas": {
        "watering":    "Drought-tolerant; 2–3 irrigations at flowering and pod development.",
        "fertilizer":  "Basal SSP; inoculate seeds with Rhizobium. Zinc Sulphate if deficient.",
        "duration":    "150–180 days (long-duration), 120–140 days (short-duration).",
        "care_tips":   "Intercrop with sorghum or maize. Prune at 60 cm to encourage branching.",
        "climate":     "Semi-arid tropical; 25–35 °C, 600–1000 mm rainfall.",
    },
    "mothbeans": {
        "watering":    "Highly drought-tolerant; 1–2 irrigations if rainfall fails during pod fill.",
        "fertilizer":  "Minimal inputs; 10 kg/ha N + 20 kg/ha P as basal is sufficient.",
        "duration":    "60–90 days.",
        "care_tips":   "Good for arid, sandy soils. Thin stand to 30 cm spacing. Monitor for pod borer.",
        "climate":     "Arid to semi-arid; 28–35 °C, as low as 200–400 mm rainfall.",
    },
    "mungbean": {
        "watering":    "Irrigate every 5–7 days during flowering; mung is sensitive to drought at pod set.",
        "fertilizer":  "DAP at sowing + Rhizobium inoculant. Foliar spray of 2% urea at flowering.",
        "duration":    "60–90 days.",
        "care_tips":   "Harvest pods as they mature to prevent shattering. Avoid late-season rains.",
        "climate":     "Tropical; 28–35 °C, 600–900 mm rainfall, short days accelerate flowering.",
    },
    "blackgram": {
        "watering":    "Moderate; irrigate at 7-day intervals during dry spells.",
        "fertilizer":  "20 kg N + 40 kg P₂O₅ per ha as basal; minimal potash needed.",
        "duration":    "70–90 days.",
        "care_tips":   "Weed control in first 30 days is critical. Yellow mosaic virus — use resistant varieties.",
        "climate":     "Tropical; 25–35 °C, 600–1000 mm; tolerates partial shade.",
    },
    "lentil": {
        "watering":    "Minimal; 1–2 supplemental irrigations at flowering and pod fill in dry years.",
        "fertilizer":  "20 kg P/ha as SSP + Rhizobium inoculant; low N requirement.",
        "duration":    "90–120 days.",
        "care_tips":   "Sow in cool season. Harvest when 90% of pods are mature to reduce losses.",
        "climate":     "Cool temperate; 15–25 °C, 250–500 mm; sensitive to frost at flowering.",
    },
    "pomegranate": {
        "watering":    "Drip irrigate at 3–5 day intervals (10–15 liters per plant/day); reduce at fruit maturity.",
        "fertilizer":  "NPK 19-19-19 monthly + compost 20 kg/plant/year. Foliar micronutrient spray twice yearly.",
        "duration":    "First commercial harvest: 2–3 years; fruit matures 5–7 months after flowering.",
        "care_tips":   "Prune to single or multi-stem. Bag fruits to prevent insect damage. Apply kaolin clay to reduce sunburn.",
        "climate":     "Semi-arid subtropical; 25–35 °C growing, cool dry winter for dormancy. Very drought-tolerant.",
    },
    "banana": {
        "watering":    "High water need — irrigate every 3–4 days (40–60 mm/week). Use drip or furrow irrigation.",
        "fertilizer":  "Heavy feeder: NPK 13-0-46 (emphasize K). 200 g N, 30 g P, 300 g K per plant split over 4 doses.",
        "duration":    "9–12 months from planting to harvest.",
        "care_tips":   "Remove suckers; retain only 1–2 followers. Prop bunches at flowering. Watch for Panama wilt.",
        "climate":     "Humid tropical; 26–30 °C, 1200–2500 mm rainfall, humidity > 75%.",
    },
    "mango": {
        "watering":    "Young trees: weekly; mature trees: every 2–3 weeks. Stop irrigation 2 months before flowering to induce blooming.",
        "fertilizer":  "NPK 12-32-16 post-harvest; repeat before flowering. Foliar Zinc + Boron at fruit set.",
        "duration":    "3–5 years to first significant harvest; fruiting season 100–120 days.",
        "care_tips":   "Prune after harvest to improve air circulation. Spray fungicide at bud break. Protect from fruit flies with bait traps.",
        "climate":     "Tropical & sub-tropical; 24–30 °C; distinct dry season needed for flowering.",
    },
    "grapes": {
        "watering":    "Drip irrigate; high demand during berry sizing, taper off before harvest.",
        "fertilizer":  "Pre-bud: NPK 20-20-20; berry sizing: 0-52-34 (K-dominant). Calcium Nitrate throughout.",
        "duration":    "First full harvest: 3 years; annual crop matures 150–180 days post-pruning.",
        "care_tips":   "Train on trellis. Prune to 2–3 buds per spur. Thin clusters at pea size to improve quality.",
        "climate":     "Mediterranean/temperate; 15–30 °C; low humidity at ripening reduces disease.",
    },
    "watermelon": {
        "watering":    "Drip irrigate; maintain consistent moisture during fruit set but reduce 1 week before harvest to concentrate sugars.",
        "fertilizer":  "NPK 20-20-20 at transplant; switch to 0-0-50 at fruit set. Boron foliar spray for pollination.",
        "duration":    "80–100 days from transplant.",
        "care_tips":   "Pollination critical — ensure bee activity. Rotate fruits to prevent flat spots. 1–2 vines per plant.",
        "climate":     "Hot & sunny; 25–35 °C, 400–600 mm or irrigated, low humidity preferred.",
    },
    "muskmelon": {
        "watering":    "Moderate; irrigate every 4–5 days. Reduce water 2 weeks before harvest for sweetness.",
        "fertilizer":  "NPK 19-19-19 at transplant; foliar Calcium at fruit set. Avoid excess N near harvest.",
        "duration":    "75–100 days.",
        "care_tips":   "Pinch main vine at 5–6 leaves to promote lateral growth. Limit to 2–3 fruits per plant.",
        "climate":     "Warm; 25–32 °C; dry conditions at harvest improve Brix (sugar) content.",
    },
    "apple": {
        "watering":    "Drip or basin irrigation every 7–10 days; critical during fruit development.",
        "fertilizer":  "NPK 12-32-16 before bud break; Urea foliar after leaf fall. Borax spray at pink bud stage.",
        "duration":    "3–5 years to first commercial harvest; annual fruiting 150–180 days.",
        "care_tips":   "Requires cross-pollination — plant 2+ varieties. Thin fruits to 1 per cluster at marble size. Winter chilling hours critical (>1000 hrs <7 °C).",
        "climate":     "Cool temperate; 20–24 °C growing season; cold winter (dormancy). 1000–1250 mm.",
    },
    "orange": {
        "watering":    "Irrigate every 7–14 days; critical at bud differentiation and fruit sizing.",
        "fertilizer":  "Split Urea 3×/year; Zinc Sulphate + MOP once after harvest.",
        "duration":    "3–4 years to first harvest; fruit mature 7–12 months post-flowering.",
        "care_tips":   "Prune dead wood annually. Collar rot management with Bordeaux paste on trunk.",
        "climate":     "Subtropical; 25–30 °C; mild winters for fruit colouring; 750–1600 mm rainfall.",
    },
    "papaya": {
        "watering":    "Irrigate every 5–7 days; never allow waterlogging — highly sensitive.",
        "fertilizer":  "Heavy feeder: 250 g N + 250 g P + 500 g K per plant per year in split doses.",
        "duration":    "9–11 months to first harvest; continues bearing for 2–3 years.",
        "care_tips":   "Stake plants. Maintain 1–2 female/hermaphrodite plants per pit. Watch for papaya mosaic virus.",
        "climate":     "Tropical; 22–30 °C; frost-free; 1000–2000 mm or irrigated.",
    },
    "coconut": {
        "watering":    "High water need; irrigate every 5–7 days in dry season (200 liters/palm/week).",
        "fertilizer":  "NPK 13-0-46 + Magnesium Sulphate twice yearly; apply in basin and cover with mulch.",
        "duration":    "5–8 years to first harvest; yields for 60–80 years.",
        "care_tips":   "Mulch basin with fronds. Harvest at correct stage for copra vs. tender coconut. Remove old leaves.",
        "climate":     "Humid tropical coast; 27–32 °C; 1500–2500 mm rainfall; tolerates coastal salinity.",
    },
    "cotton": {
        "watering":    "Irrigate every 10–12 days; critical at squaring, flowering, and boll development. Stop 4 weeks before picking.",
        "fertilizer":  "Split N: 50% basal + 25% at squaring + 25% at flowering. Full P & K as basal.",
        "duration":    "150–180 days.",
        "care_tips":   "Monitor for bollworm — use pheromone traps. Defoliate before mechanical harvest.",
        "climate":     "Semi-arid; 25–35 °C; 500–1000 mm; long frost-free season needed.",
    },
    "jute": {
        "watering":    "Rainfed crop suited to monsoon; ensure good drainage to prevent rot.",
        "fertilizer":  "60 kg N + 30 kg P₂O₅ per ha; apply N in two splits.",
        "duration":    "100–120 days.",
        "care_tips":   "Harvest at 50% flowering stage for best fibre quality. Ret (soak) stalks 14–20 days post-harvest.",
        "climate":     "Tropical humid; 24–37 °C; 1500–2000 mm, high humidity.",
    },
    "coffee": {
        "watering":    "Drip or sprinkler; 150–200 mm/month during growing season. Dry spell of 2–3 months triggers flowering.",
        "fertilizer":  "NPK 17-17-17 quarterly + organic compost (mulch ring). Foliar Zinc + Boron twice yearly.",
        "duration":    "3–4 years to first significant crop; annual berry maturation 9–11 months.",
        "care_tips":   "Shade management critical — maintain 30–40% shade canopy. Prune after harvest. Pulp cherries promptly.",
        "climate":     "Tropical highland; 18–24 °C; 1500–2500 mm; no frost; altitude 600–2000 m.",
    },
}

# Default for any crop not in the detail map
DEFAULT_GUIDANCE = {
    "watering":   "Water regularly based on soil moisture; avoid waterlogging.",
    "fertilizer": "Follow soil test recommendations. Apply balanced NPK at sowing.",
    "duration":   "Consult local agricultural extension for specific variety duration.",
    "care_tips":  "Monitor for pests and diseases. Maintain weed control especially in early stages.",
    "climate":    "Ensure crop is grown in suitable season for your region.",
}


def get_fertilizer(crop: str) -> str:
    """Return fertilizer recommendation for a given crop."""
    return FERTILIZER_MAP.get(crop.lower(), "Balanced NPK (10-26-26) — consult local agronomist")


def get_guidance(crop: str) -> dict:
    """Return detailed next-step guidance for a given crop."""
    return CROP_GUIDANCE.get(crop.lower(), DEFAULT_GUIDANCE)


def format_input_for_model(n, p, k, temp, humidity, ph, rainfall) -> list:
    """Package user inputs into a feature list for the model."""
    return [[float(n), float(p), float(k), float(temp), float(humidity), float(ph), float(rainfall)]]


def validate_inputs(n, p, k, temp, humidity, ph, rainfall) -> tuple[bool, str]:
    """
    Validate that inputs are within agronomically sensible ranges.
    Returns (is_valid, error_message).
    """
    checks = [
        (0 <= n <= 140,       "Nitrogen (N) should be between 0 and 140 kg/ha."),
        (5 <= p <= 145,       "Phosphorus (P) should be between 5 and 145 kg/ha."),
        (5 <= k <= 205,       "Potassium (K) should be between 5 and 205 kg/ha."),
        (8 <= temp <= 44,     "Temperature should be between 8 °C and 44 °C."),
        (14 <= humidity <= 100, "Humidity should be between 14% and 100%."),
        (3.5 <= ph <= 9.5,    "pH should be between 3.5 and 9.5."),
        (20 <= rainfall <= 300, "Rainfall should be between 20 mm and 300 mm."),
    ]
    for condition, message in checks:
        if not condition:
            return False, message
    return True, ""
