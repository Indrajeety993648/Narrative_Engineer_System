# Solution Documentation

## Narrative Transformation Engine — Technical Deep Dive

---

## 1. Pipeline Architecture

```
                            ┌─────────────────────────────────────┐
                            │    NARRATIVE TRANSFORMATION         │
                            │           PIPELINE                  │
                            └─────────────────────────────────────┘
                                            │
            ┌───────────────────────────────┼───────────────────────────────┐
            ▼                               ▼                               ▼
    ┌───────────────┐              ┌───────────────┐              ┌───────────────┐
    │   KNOWLEDGE   │              │     SCENE     │              │    QUALITY    │
    │     BASE      │              │   GENERATION  │              │    CONTROL    │
    │               │              │               │              │               │
    │ ┌───────────┐ │              │ ┌───────────┐ │              │ ┌───────────┐ │
    │ │Characters │ │───────────▶  │ │  Prompt   │ │───────────▶  │ │  Cliché   │ │
    │ │ Mappings  │ │              │ │ Assembly  │ │              │ │ Detection │ │
    │ └───────────┘ │              │ └───────────┘ │              │ └───────────┘ │
    │ ┌───────────┐ │              │ ┌───────────┐ │              │ ┌───────────┐ │
    │ │Plot Beat  │ │              │ │   LLM     │ │              │ │ Artifact  │ │
    │ │ Functions │ │              │ │   Call    │ │              │ │ Sanitize  │ │
    │ └───────────┘ │              │ └───────────┘ │              │ └───────────┘ │
    │ ┌───────────┐ │              │ ┌───────────┐ │              │ ┌───────────┐ │
    │ │  Voice    │ │              │ │  Context  │ │              │ │ Rewrite   │ │
    │ │  Guides   │ │              │ │  Chaining │ │              │ │   Loop    │ │
    │ └───────────┘ │              │ └───────────┘ │              │ └───────────┘ │
    └───────────────┘              └───────────────┘              └───────────────┘
                                            │
                                            ▼
                            ┌───────────────────────────────┐
                            │          ASSEMBLY             │
                            │  ┌─────────────────────────┐  │
                            │  │ Structure + Chat Logs   │  │
                            │  │ + Epilogue → Final MD   │  │
                            │  └─────────────────────────┘  │
                            └───────────────────────────────┘
```

---

## 2. The Core Insight: Transformation as Mapping

The fundamental design decision was treating narrative transformation as a **systematic mapping problem** rather than ad-hoc prompt engineering.

### Why This Matters

Traditional approach: _"Write Romeo and Juliet but in Silicon Valley"_

- Unpredictable results
- No reproducibility
- No framework for other transformations

**My approach**: Map each **function** from source to target explicitly:

```python
TRANSFORMATION_MAP = {
    "feud_cause":    ("Ancient grudge",     "AI philosophy war"),
    "stakes":        ("Family honor",       "$50B ARIA contract"),
    "violence":      ("Swords, poison",     "Data leaks, career destruction"),
    "authority":     ("Prince of Verona",   "ARIA contract committee"),
    "banishment":    ("Exile from city",    "Fired, blacklisted, NDA"),
    "fake_death":    ("Poison sleep",       "Fake engagement as cover"),
    "miscommunication": ("Letter lost",     "Message intercepted"),
}
```

### The Principle

> **Preserve FUNCTION, transform FORM.**

The balcony scene isn't about a balcony—it's about **secret declaration of love despite danger**.

In 2035, that's a 2 AM video call: Julia on her balcony, Ryan in his car in a parking garage, knowing security logs could expose them.

---

## 3. Problems Encountered & Solutions

### Problem 1: `<think>` Tag Leakage

**What Happened**:
Some LLM responses (especially from reasoning-optimized models) contained internal reasoning wrapped in `<think>...</think>` tags. These leaked into final output:

```
<think>
Okay, the user wants me to write a scene about Ryan and Julia meeting...
Let me think about how to show attraction through dialogue...
</think>

The conference room buzzed with...
```

**Root Cause**:
Models trained with chain-of-thought reasoning sometimes output their reasoning process, especially when prompts are complex.

**Solution**:
Aggressive sanitization on **every** LLM response:

```python
def sanitize(text: str) -> str:
    # Handle closed tags
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    # Handle UNCLOSED tags (model hit token limit mid-thought)
    text = re.sub(r'<think>.*$', '', text, flags=re.DOTALL)
    # Handle chain-of-thought preambles
    text = re.sub(r'^Okay[,.]?\s*(let|I).*?\n+', '', text)
    return text
```

**Key Insight**: You must handle **unclosed** tags too—if the model hits token limit mid-reasoning, the closing tag never appears.

---

### Problem 2: Cliché Accumulation

**What Happened**:
LLMs gravitate toward familiar phrases for emotional scenes:

```
❌ "Their eyes locked across the crowded room"
❌ "Her heart pounded in her chest"
❌ "The air was heavy with tension"
❌ "Suddenly, he realized..."
```

These appeared in nearly every scene, destroying literary quality.

**Solution**:
Two-phase quality control:

1. **Detection**: Explicit banned phrase list checked against output
2. **Rewrite**: If found, scene sent back with specific replacement instructions

```python
BANNED = ["eyes locked", "heart pounded", "the air was heavy", "suddenly", ...]

def fix_cliches(scene: str, found: List[str]) -> str:
    prompt = f"""REWRITE to remove: {found}

    REPLACEMENTS:
    - "eyes locked" → describe what they NOTICE about each other
    - "heart pounded" → show through HANDS, BREATHING, MOVEMENT
    - "suddenly" → delete entirely, just describe what happens

    SCENE: {scene}"""
    return llm(prompt, temp=0.5)
```

**Limitation**: The banned list is currently **static**. For other stories, different clichés would emerge. Future improvement: dynamic cliché detection using embedding similarity.

---

### Problem 3: Character Voice Bleeding

**What Happened**:
Ryan and Julia started sounding identical—both using the same metaphors, same sentence structures.

**Root Cause**:
LLMs regress toward "average" voice when not strongly constrained.

**Solution**:
Explicit voice guides in every prompt, with **distinct reference points**:

```python
# RYAN: Poetry, idealism
"voice": "Quotes Neruda/Rumi. Emergence metaphors. Earnest, wears heart on sleeve."

# JULIA: Technical, guarded
"voice": "Technical metaphors for emotion. Camus references. Sharp, devastating when open."
```

**Verification**: Added instruction in system prompt:

> _"If you can swap their dialogue and it still works, you've failed."_

---

### Problem 4: Context Degradation

**What Happened**:
By Scene 8, the LLM had "forgotten" events from Scene 2, creating continuity errors.

**Solution**:
Rolling context summary injected into each prompt:

```python
context = ""
for scene in scenes:
    text = generate_scene(scene, context)
    context += f" {scene['name']}: {scene['what'][:50]}..."  # Append summary
```

This keeps context manageable while maintaining narrative coherence.

---

### Problem 5: Truncation / Incomplete Sentences

**What Happened**:
Some scenes ended mid-sentence:

```
"Ryan stared at the notification, his coffee growing cold as the"
```

**Root Cause**:
Token limit hit before scene completion.

**Solution**:

- Set `max_tokens` to 2x target word count
- Enforce clean sentence endings in assembly
- Post-processing trim to last complete sentence if needed

---

## 4. Alternatives Considered

| Approach                 | Pros                     | Cons                       | Decision    |
| ------------------------ | ------------------------ | -------------------------- | ----------- |
| **Single mega-prompt**   | Simple, one call         | No control, inconsistent   | ❌ Rejected |
| **Scene-by-scene**       | Structured, controllable | More API calls             | ✅ Chosen   |
| **RAG with source text** | Reference original       | Copyright risk, complexity | ❌ Rejected |
| **Fine-tuned model**     | Best consistency         | Time, compute, overkill    | ❌ Rejected |

### Why Scene-by-Scene Won

Multi-stage pipelines give you **control points**:

- Inject context between scenes
- Validate output at each stage
- Rewrite specific scenes without regenerating everything
- Different temperatures for different tasks (creative=0.8, fix=0.5)

---

## 5. Prompting Strategy

### Negative Examples > Positive Examples

**Why**: Positive examples get copied verbatim. Negative examples set boundaries.

```python
# ❌ BAD (gets copied)
PROMPT = "Write like this: 'Her fingers hovered over delete...'"

# ✅ GOOD (sets boundaries)
PROMPT = "NEVER write: 'eyes locked', 'heart pounded', 'suddenly'"
```

### Voice Through Reference Points

Instead of describing voice abstractly, I anchored each character to **specific references**:

- **Ryan**: Neruda, Rumi → poetic, earnest, open
- **Julia**: Camus → philosophical, guarded, sharp

The LLM knows these authors' styles, so the association carries implicit voice guidance.

---

## 6. What I Would Do Differently

### With More Time

1. **Dynamic Cliché Detection**: Use embedding similarity to catch clichés not in static list

2. **Global State Tracking**: Track used quotes/phrases across ALL scenes to prevent repetition

3. **Validation Loop**: Reject and regenerate if output fails quality threshold

4. **A/B Testing**: Generate multiple versions of key scenes, score them, pick best

### For Production

```python
# Ideal architecture
class NarrativeTransformer:
    def __init__(self, source: str, target_world: str):
        self.knowledge_base = self.build_kb(source, target_world)
        self.state = GlobalState()  # Track everything

    def transform(self) -> str:
        scenes = []
        for beat in self.knowledge_base.plot_beats:
            scene = self.generate_with_retry(beat, max_attempts=3)
            self.state.track(scene)  # Update global state
            scenes.append(scene)
        return self.assemble(scenes)
```

---

## 7. The Clever Idea: Transformation as Platform

The `TRANSFORMATION_MAP` structure isn't just for Romeo & Juliet. It's a **framework** for any transformation:

```python
# Dracula → Silicon Valley
TRANSFORMATION_MAP = {
    "monster": ("Vampire", "VC who drains startups"),
    "feeding": ("Blood", "Equity"),
    "infection": ("Bite", "Term sheet"),
    ...
}

# Odyssey → Mars Mission
TRANSFORMATION_MAP = {
    "home": ("Ithaca", "Earth"),
    "journey": ("Mediterranean", "Solar system"),
    "obstacles": ("Monsters", "Technical failures"),
    ...
}
```

By abstracting transformation as **data structure** rather than code, the system becomes a platform, not a script.

---

## 8. Technical Stats

| Metric          | Value             |
| --------------- | ----------------- |
| Code size       | ~350 lines        |
| API calls/run   | 15-20             |
| Generation time | 60-90 seconds     |
| Output length   | 1,200-1,500 words |
| Clichés caught  | 5-15 per run      |

---

## 9. Conclusion

The core insight of this project: **narrative transformation is a mapping problem**.

When you understand that the balcony scene is about _secret declaration despite danger_—not balconies—you can transform it to any context while preserving emotional truth.

The system I built demonstrates this with Romeo & Juliet → AI Labs, but the architecture extends to any public domain source and any target world.

The feud is always absurd. The love is always real. The waste is always the point.

That's what survives transformation.

---

_Built with Groq API (Llama 3.3 70B) • Python 3.10+_
