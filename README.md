# 🎭 Strange Attractors

> _"Two households, both alike in dignity... in fair Silicon Valley where we lay our scene."_

A **Narrative Transformation Engine** that reimagines Shakespeare's Romeo & Juliet as a tragedy of rival AI research labs racing toward a $50 billion government contract.

---

## The Transformation

```
         VERONA, 1597                    SILICON VALLEY, 2035
    ┌─────────────────────┐          ┌─────────────────────┐
    │  Montagues    vs    │    ──▶   │  Prometheus AI  vs  │
    │     Capulets        │          │     Athena Labs     │
    ├─────────────────────┤          ├─────────────────────┤
    │  Blood feud         │    ──▶   │  AI safety war      │
    │  Family honor       │    ──▶   │  $50B ARIA contract │
    │  Sword & poison     │    ──▶   │  Data leaks & ruin  │
    │  Secret marriage    │    ──▶   │  Secret collaboration│
    │  Banishment         │    ──▶   │  Fired, blacklisted │
    │  Double death       │    ──▶   │  Both leak everything│
    └─────────────────────┘          └─────────────────────┘
```

---

## Quick Start

```bash
# Navigate to code folder
cd Narrative_system
# Option 1: Direct run (auto-installs dependencies)
python run.py

# Option 2: Manual install first
pip install groq
python run.py

# Option 3: Using virtual environment (recommended for Arch Linux)
python -m venv venv
source venv/bin/activate
pip install groq
python run.py
```

Output: `strange_attractors.md` — a modern tragedy in ~1,500 words.

> **Note**: The script auto-installs the `groq` package if not found.

---

## The Story

**Day 1**: They meet at an AI conference. He's Prometheus—move fast, break things. She's Athena—responsible AI, methodical. They argue. They can't look away.

**Day 3**: Secret video call at 2 AM. She's on her balcony. He's in a parking garage. They know this is dangerous. They choose each other anyway.

**Day 8**: Her cousin finds the security logs. Information warfare begins. His best friend's therapy records leaked. Careers destroyed. Retaliation.

**Day 12**: She fakes an engagement as cover to leak both companies' research. He only sees the announcement. Thinks she betrayed him.

**Day 13**: He releases everything. Hours later, her leak goes live. Same idea, executed independently. Both destroyed. Both alive.

**Day 14**: The contract is cancelled. The research is public. They have nothing left except each other.

_Was it worth it?_

---

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  KNOWLEDGE  │ ──▶ │    SCENE    │ ──▶ │   QUALITY   │ ──▶ │  ASSEMBLY   │
│    BASE     │     │  GENERATOR  │     │   CONTROL   │     │             │
├─────────────┤     ├─────────────┤     ├─────────────┤     ├─────────────┤
│ • Character │     │ • Per-scene │     │ • Cliché    │     │ • Narrative │
│   mappings  │     │   prompts   │     │   detection │     │   structure │
│ • Plot beat │     │ • Context   │     │ • Rewrite   │     │ • Chat logs │
│   functions │     │   chaining  │     │   loop      │     │ • Epilogue  │
│ • Voice     │     │ • LLM calls │     │ • Sanitize  │     │             │
│   guides    │     │             │     │   artifacts │     │             │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
```

---

## The Key Insight

**Transformation is mapping, not prompting.**

Every element of the source maps to the target through explicit rules:

| Source Function          | Shakespeare          | Silicon Valley           |
| ------------------------ | -------------------- | ------------------------ |
| **The Feud**             | Ancient grudge       | AI philosophy war        |
| **The Violence**         | Swords kill bodies   | Data leaks kill careers  |
| **The Authority**        | Prince of Verona     | ARIA contract committee  |
| **The Miscommunication** | Letter never arrives | Message intercepted      |
| **The Sacrifice**        | Fake death by poison | Fake engagement as cover |

This makes the system **reproducible** and **extensible** to other transformations.

---

## Files

| File                               | Purpose                       |
| ---------------------------------- | ----------------------------- |
| `run.py`                           | Complete pipeline (350 lines) |
| `strange_attractors_SUBMISSION.md` | Story output                  |
| `SOLUTION_DOCUMENTATION.md`        | Deep technical analysis       |

---

## Sample Output

> "I believe consciousness is the universe figuring out how to look at itself." Ryan turned to face her fully. "That's not romantic in the flowers-and-chocolates sense. It's romantic in the 'we're all going to die but it matters anyway' sense."
>
> "Camus."
>
> "Camus understood systems. He just called them absurd instead of emergent."
>
> Julia's mouth twitched—not quite a smile. "You've read _The Myth of Sisyphus_."
>
> "I've read everything. It's a defense mechanism. If you know enough quotes, you can avoid having original thoughts."

---

## Why This Matters

This isn't just about retelling a story. It's about understanding **what makes stories work**—the functions beneath the forms—and building systems that can preserve emotional truth across any transformation.

The feud is always absurd. The love is always real. The waste is always the point.

---
