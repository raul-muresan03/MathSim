import json
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Optional

from database import get_db
from dependencies import get_current_user
from fastapi import APIRouter, Depends, HTTPException
from models import Simulation, User
from sqlalchemy.orm import Session

router = APIRouter(prefix="/api", tags=["stats"])


@router.get("/users/{username}/stats")
async def user_stats(
    username: str,
    days: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.username != username:
        raise HTTPException(status_code=403, detail="Acces interzis.")

    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    query = db.query(Simulation).filter(Simulation.user_id == user.id)
    if days:
        cutoff = datetime.now() - timedelta(days=days)
        query = query.filter(Simulation.created_at >= cutoff)

    sims = query.order_by(Simulation.created_at.asc()).all()

    if not sims:
        return {
            "username": username,
            "total_simulations": 0,
            "avg_score": 0,
            "total_grids": 0,
            "total_correct": 0,
            "best_chapter": None,
            "worst_chapter": None,
            "trend": [],
            "chapter_breakdown": [],
        }

    total_sims = len(sims)
    avg_score = round(sum(s.score for s in sims) / total_sims, 1)
    total_grids = sum(s.total_grids for s in sims)
    total_correct = sum(s.correct for s in sims)

    chapter_stats = defaultdict(lambda: {"correct": 0, "total": 0})
    for sim in sims:
        if not sim.details_json:
            continue
        details = json.loads(sim.details_json)
        for d in details:
            ch = d.get("chapter", "unknown")
            chapter_stats[ch]["total"] += 1
            if d.get("is_correct"):
                chapter_stats[ch]["correct"] += 1

    chapter_breakdown = []
    for ch, data in chapter_stats.items():
        accuracy = round((data["correct"] / data["total"]) * 100, 1) if data["total"] > 0 else 0
        chapter_breakdown.append({
            "chapter": ch,
            "correct": data["correct"],
            "total": data["total"],
            "accuracy": accuracy,
        })

    chapter_breakdown.sort(key=lambda x: x["accuracy"], reverse=True)
    best_chapter = chapter_breakdown[0] if chapter_breakdown else None
    worst_chapter = chapter_breakdown[-1] if chapter_breakdown else None

    trend = []
    for i, sim in enumerate(sims, 1):
        trend.append({
            "sim": f"#{i}",
            "score": sim.score,
            "date": sim.created_at.strftime("%d/%m") if sim.created_at else "",
        })

    return {
        "username": username,
        "total_simulations": total_sims,
        "avg_score": avg_score,
        "total_grids": total_grids,
        "total_correct": total_correct,
        "best_chapter": best_chapter,
        "worst_chapter": worst_chapter,
        "trend": trend,
        "chapter_breakdown": chapter_breakdown,
    }
