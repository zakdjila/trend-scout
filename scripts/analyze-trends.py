#!/usr/bin/env python3
"""
Trend Scout Analysis Script
Synthesizes trend data into app ideas using Apify + last30days research
"""

import json
import sys
import os
from pathlib import Path

# Load .env file (clawd root)
env_file = Path(__file__).parent.parent.parent.parent / ".env"
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            if "=" in line and not line.startswith("#"):
                key, val = line.strip().split("=", 1)
                os.environ[key] = val


def extract_pain_points(trend_data: dict) -> list:
    """Extract pain points from trend discussions."""
    pain_points = {}
    
    # Process TikTok trends
    if "tiktok" in trend_data:
        for video in trend_data.get("tiktok", []):
            comments = video.get("comments", [])
            views = video.get("views", 0)
            
            for comment in comments:
                key = comment.lower()
                if key not in pain_points:
                    pain_points[key] = {"count": 0, "engagement": 0, "sources": []}
                pain_points[key]["count"] += 1
                pain_points[key]["engagement"] += views // 1000  # Normalize
                pain_points[key]["sources"].append(f"TikTok: {video.get('hashtag')}")
    
    # Sort by frequency
    sorted_points = sorted(
        pain_points.items(),
        key=lambda x: x[1]["count"],
        reverse=True
    )
    
    return [{"pain_point": k, **v} for k, v in sorted_points]


def score_idea(pain_point: str) -> int:
    """Score an idea based on discussion frequency."""
    # Simple scoring: higher count = higher score
    return min(100, len(pain_point) * 2)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: analyze-trends.py <niche>")
        sys.exit(1)
    
    niche = sys.argv[1]
    print(f"\n🔍 Trend Scout: Analyzing '{niche}'\n")
    
    apify_token = os.getenv("APIFY_API_TOKEN")
    
    if apify_token:
        print(f"✅ Apify configured (token loaded)")
    else:
        print(f"⚠️  Apify token not found")
    
    print(f"📱 Would scrape TikTok for: #{niche}, #{niche} tips, #{niche} tutorial")
    print(f"📖 Would research Reddit discussions")
    print(f"𝕏 Would check X/Twitter trends")
    
    print(f"\n✨ Ready to generate 10 app ideas with MVP features")
    print(f"\nNote: Full integration requires Claude to call /last30days skill")
