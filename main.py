from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List

app = FastAPI(title="RegenRoute AI API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class FarmProfile(BaseModel):
    farm_size: float = Field(gt=0)
    soil_health: float = Field(ge=0, le=100)
    water_stress: float = Field(ge=0, le=100)
    crop_diversity: float = Field(ge=0, le=100)
    rainfall_reduction: float = Field(ge=0, le=100)
    budget: float = Field(ge=0)

class RouteStep(BaseModel):
    year: str
    practice: str
    reason: str
    impact: int

class RouteResponse(BaseModel):
    regeneration_score: int
    summary: str
    reasoning: str
    route: List[RouteStep]

def clamp(v, lo=0, hi=100):
    return max(lo, min(hi, v))

def optimize(profile: FarmProfile):
    # Transparent baseline score: soil + inverse water stress + diversity + climate resilience.
    climate_resilience = 100 - profile.rainfall_reduction
    score = round((profile.soil_health + (100-profile.water_stress) +
                   profile.crop_diversity + climate_resilience) / 4)

    route = [
        RouteStep(
            year="Year 1",
            practice="Residue management + mulch",
            reason="Low-cost foundation that improves organic matter and reduces evaporation.",
            impact=12
        ),
        RouteStep(
            year="Year 2",
            practice="Cover cropping",
            reason="Protects soil, improves water retention and supports biological activity.",
            impact=18
        ),
        RouteStep(
            year="Year 3",
            practice="Crop diversification",
            reason="Reduces single-crop dependency and spreads climate and pest risk.",
            impact=21
        ),
        RouteStep(
            year="Year 4",
            practice="Reduced tillage + agroforestry edge",
            reason="Strengthens soil structure and builds long-term ecosystem resilience.",
            impact=25
        ),
    ]

    if profile.water_stress > 60 or profile.rainfall_reduction >= 25:
        route[0] = RouteStep(
            year="Year 1",
            practice="Mulching + water harvesting",
            reason="Water resilience is prioritized before practices that may increase seasonal water demand.",
            impact=15
        )

    if profile.soil_health < 45:
        route[1] = RouteStep(
            year="Year 2",
            practice="Compost + biological soil restoration",
            reason="Weak soil function should be restored before increasing cropping complexity.",
            impact=20
        )

    if profile.crop_diversity < 30:
        route[2] = RouteStep(
            year="Year 3",
            practice="Intercropping + crop rotation",
            reason="Low diversity creates a strong opportunity to increase functional resilience.",
            impact=22
        )

    if profile.budget < 18000:
        route[3] = RouteStep(
            year="Year 4",
            practice="Reduced tillage",
            reason="A lower-cost resilience step selected under the current budget constraint.",
            impact=20
        )

    reasons = []
    if profile.water_stress > 60 or profile.rainfall_reduction >= 25:
        reasons.append("water resilience is the first priority")
    if profile.soil_health < 45:
        reasons.append("soil restoration is prioritized")
    if profile.crop_diversity < 30:
        reasons.append("diversification is a high-value later intervention")
    if not reasons:
        reasons.append("foundation practices are sequenced before higher-complexity interventions")

    summary = (
        f"Adaptive {len(route)}-year route for a {profile.farm_size:g}-acre farm, "
        f"balancing soil recovery, water resilience, diversity and budget."
    )
    reasoning = "; ".join(reasons).capitalize() + "."

    return RouteResponse(
        regeneration_score=clamp(score),
        summary=summary,
        reasoning=reasoning,
        route=route
    )

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "RegenRoute AI"}

@app.post("/api/route", response_model=RouteResponse)
def create_route(profile: FarmProfile):
    return optimize(profile)
