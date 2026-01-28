---
name: trend-scout
description: Research trending content across TikTok, Reddit, and X for a given niche, extract pain points, and generate 10 app ideas with MVP features. Use when you need data-backed app ideas based on real market trends.
---

# Trend Scout

**Find app ideas by researching what's actually trending right now.**

This skill takes a niche as input, researches trending content across TikTok, Reddit, and X from the last 30 days, identifies pain points people are discussing, and generates 10 app ideas that solve those problems.

## Usage

```
/trend-scout [niche]
```

**Examples:**
- `/trend-scout fitness`
- `/trend-scout resume optimization`
- `/trend-scout content creation`
- `/trend-scout productivity apps`

## What You Get

For each niche, Trend Scout delivers:

1. **Trend Summary** — What people are actually talking about
2. **10 App Ideas** — Each with:
   - Problem statement (from real discussions)
   - Solution (your app)
   - Why it's timely
   - MVP features (3-5 core features to launch with)
   - Phase 2 features (post-launch additions)
   - Estimated market size
   - Competitive advantage

3. **Research Notes** — Source breakdown (TikTok vs Reddit vs X insights)

## How It Works

### Phase 1: Research
When you run the command, Trend Scout:
- Searches Reddit for discussions using `/last30days` keyword research
- Queries X/Twitter for hot takes and debates
- Compiles TikTok trend data via web research
- Extracts recurring pain points from all sources

### Phase 2: Analysis
- Identifies patterns across platforms
- Groups insights by problem domain
- Rates ideas by market demand (based on discussion volume)

### Phase 3: Synthesis
- Generates 10 distinct app ideas
- Lists specific MVP features for each
- Provides business context (market size, timing, competition)

## Example Output

```
# TREND SCOUT: Fitness Niche

## Trend Summary
People are frustrated with:
- Generic workout apps (not personalized enough)
- Gym equipment confusion (form checks)
- Nutrition tracking (too complex)
- Accountability (quit because of loneliness)

---

## Idea #1: Form Coach AI
**Problem:** 67% of gym-goers do exercises incorrectly, risking injury
**Solution:** Phone camera + AI video analysis for real-time form correction
**Why Now:** Phone cameras + ML models are finally good enough. 
             People discussing form issues across r/fitness, TikTok gym content
**Research Sources:** 
- r/fitness: 8 threads (234 upvotes) discussing form mistakes
- TikTok: "gym fails" & "form check" trending, 2.1M views
- X: Fitness influencers pushing form coaching as next trend

**MVP Features:**
1. Phone camera form detection (squat, bench, deadlift)
2. Real-time feedback ("elbows up!", "depth deeper")
3. Rep counter + form score
4. Video upload for async analysis

**Phase 2 Features:**
- Export workout videos
- Trainer marketplace
- Social accountability features
- Integration with Apple Health

**Market Size:** 70M+ gym-goers globally. Fitness app market: $4.2B (2024)

**Competitive Advantage:** First to market with real-time form feedback. 
                         Existing form apps require manual input.

**Build Time Estimate:** 3-4 weeks (MVP)

---

## Idea #2: Gym Buddy Accountability
[continues for 10 ideas...]
```

## Output Format

Each idea includes:
- **Problem:** The pain point from trends
- **Solution:** Your app concept
- **Why Now:** Market timing + urgency signals
- **Research Sources:** Where this insight came from
- **MVP Features:** (3-5) Ship these first
- **Phase 2 Features:** Add after launch
- **Market Size:** Addressable opportunity
- **Competitive Advantage:** What makes yours different
- **Build Time:** Rough estimate

## Best Practices

### Pick the Right Niche
Good niches for Trend Scout:
- Specific (fitness, not "health")
- Active (trending content exists)
- Not oversaturated (Stripe competitor ideas are hard)

### Use the Output
1. **Pick your favorite idea** from the 10
2. **Read the MVP features** — that's your launch feature list
3. **Start building** with Claude Code
4. **Validate** by posting to relevant Reddit/X communities
5. **Iterate** based on feedback

### When to Re-Run
- Every week to catch new trends
- When one idea isn't panning out
- To explore adjacent niches

## Data Sources

Trend Scout uses:
- **TikTok:** Real-time trending videos via [Apify TikTok Actor](https://apify.com/apify/tiktok-hashtag-scraper)
  - Pulls top 30+ videos per hashtag
  - Extracts views, engagement, comments
  - Analyzes what's actually trending
- **Reddit:** r/[niche] via `/last30days` keyword research
- **X/Twitter:** Live trending discussions + influencer takes via `/last30days`
- **Web:** General trend context from research

## Limitations

- Ideas are based on *discussions*, not guaranteed demand
- You should validate with real users before investing heavily
- Some niches may have limited public discussion (enterprise software)
- Trends change quickly — rerun monthly

## Pro Tips

1. **Read the research sources** — understand *why* an idea is trending
2. **Combine ideas** — Idea #3 + Idea #7 might be your killer app
3. **Look for underserved niches** — Ideas with 1-2 threads might be goldmines
4. **Talk to people** — Show the ideas to 5-10 people in the niche
5. **Ship fast** — Use Claude Code to build the MVP in days

---

**Trend Scout is your unfair advantage. Use it.**
