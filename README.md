# Trend Scout

**Data-backed app ideas from real market trends.**

Find what's actually trending on TikTok, Reddit, and X — then get 10 app ideas that solve the pain points people are discussing.

## Quick Start

```
/trend-scout fitness
/trend-scout resume optimization
/trend-scout content creation
```

## What's Inside

- **SKILL.md** — Complete instructions and examples
- **scripts/analyze-trends.py** — Trend analysis engine
- **resources/feature-templates.json** — MVP feature templates by category

## How It Works

1. **You give a niche** → "fitness"
2. **Trend Scout researches** → Finds trending TikToks, Reddit threads, X posts
3. **Extracts pain points** → What are people actually complaining about?
4. **Generates 10 ideas** → Each with MVP features, market size, timing
5. **You pick one** → Start building immediately

## Example Output

```
# Idea #1: Form Coach AI
Problem: 67% of gym-goers do exercises incorrectly
Solution: Phone camera + AI for real-time form correction
Why Now: TikTok "gym fails" trending, people discussing form
MVP Features:
  - Phone camera form detection
  - Real-time feedback
  - Rep counter
  - Video upload analysis
```

## Data Sources

- **Reddit:** Via `/last30days` skill + keyword research
- **X/Twitter:** Live trending discussions
- **TikTok:** Web research + trend data
- **Web:** General context

## Use Cases

1. **Daily idea generation** — Spend 5 min, get 10 build-ready ideas
2. **Market validation** — See if people are actually asking for your idea
3. **Niche exploration** — Find adjacent niches worth building in
4. **Competitive research** — Understand what's working for others

## Integration with Claude Code

Once you have an idea:

```
1. Run /trend-scout fitness
2. Pick Idea #3 (Form Coach)
3. Ask Claude Code: "Build Form Coach MVP with these features..."
4. Use Claude Code to scaffold the app
5. Validate with real users
```

## Files

```
trend-scout/
├── SKILL.md                 ← Read this first
├── README.md               ← You are here
├── scripts/
│   └── analyze-trends.py   ← Trend analysis logic
└── resources/
    └── feature-templates.json ← MVP templates
```

## Pro Tips

1. **Rerun monthly** — Trends change, find new ideas
2. **Combine ideas** — Pick features from multiple ideas
3. **Validate early** — Show ideas to 5-10 people in niche
4. **Ship MVP fast** — Use Claude Code to build in days
5. **Look for underserved angles** — Ideas with 1-2 threads might be goldmines

## Limitations

- Based on public discussions (not guaranteed demand)
- Some niches have limited data (enterprise software)
- Validate with real users before heavy investment
- Trends move fast — rerun to catch new ones

---

**Trend Scout: Your unfair advantage in finding what to build.**
