# ================================================================================
# 🎭 NARRATIVE TRANSFORMATION ENGINE
# ================================================================================
# Romeo & Juliet → Rival AI Labs, Silicon Valley 2035
#
# A systematic approach to transforming classic narratives while preserving
# emotional truth, character archetypes, and thematic resonance.
# ================================================================================


# Setup
try:
    from groq import Groq
except ImportError:
    import subprocess, sys
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "groq", "-q"])
    except subprocess.CalledProcessError:
        try:
            subprocess.check_call([sys.executable, "-m", "ensurepip", "--upgrade"])
            subprocess.check_call([sys.executable, "-m", "pip", "install", "groq", "-q"])
        except Exception as e:
            print("ERROR: Could not install 'groq'. Please install pip or run inside a virtualenv.")
            raise
    from groq import Groq

import time, json, random, re
from dataclasses import dataclass
from typing import List
from functools import wraps

# ================================================================================
# CONFIGURATION
# ================================================================================
API_KEY = "Add_YOUR_API_KEY_HERE"
MODEL = "ADD_MODEL_NAME_HERE"
client = Groq(api_key=API_KEY)

# ================================================================================
# 🧹 OUTPUT SANITIZATION
# ================================================================================
# PROBLEM: LLMs leak internal reasoning (<think> tags), chain-of-thought preambles
# SOLUTION: Aggressive regex sanitization on EVERY response

def sanitize(text: str) -> str:
    """Remove all LLM artifacts from output."""
    if not text: return ""
    
    # Remove <think>...</think> blocks (closed and unclosed)
    text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL | re.IGNORECASE)
    text = re.sub(r'<think>.*$', '', text, flags=re.DOTALL | re.IGNORECASE)
    
    # Remove chain-of-thought preambles
    for pattern in [r'^Okay[,.]?\s*(let|I).*?\n+', r'^(Let me|Here|Sure|I\'ll).*?\n+']:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE | re.MULTILINE)
    
    # Remove markdown wrappers and scene headers
    if text.strip().startswith('```'):
        text = re.sub(r'^```\w*\n?|```\s*$', '', text.strip())
    text = re.sub(r'^(Scene|Day|Part|Act)\s*\d+.*?\n+', '', text, flags=re.IGNORECASE | re.MULTILINE)
    
    return re.sub(r'\n{3,}', '\n\n', text).strip()

# ================================================================================
# 🚫 BANNED PHRASES
# ================================================================================
BANNED = [
    "the air was heavy", "tension was palpable", "silence was deafening",
    "heart pounded", "heart racing", "pulse quickened", "blood ran cold",
    "eyes locked", "eyes met", "eyes narrowed", "gaze drifted",
    "mask of", "weight of", "suddenly", "in that moment", "just then",
    "like two magnets", "electricity between", "time stood still"
]

def find_cliches(text: str) -> List[str]:
    return [p for p in BANNED if p.lower() in text.lower()]

# ================================================================================
# 📊 METRICS
# ================================================================================
@dataclass
class Metrics:
    calls: int = 0
    time_ms: float = 0
    rewrites: int = 0
    cliches: int = 0
    
    def log(self, ms): self.calls += 1; self.time_ms += ms
    def summary(self):
        print(f"\n📊 API: {self.calls} calls | {self.time_ms/1000:.1f}s | {self.rewrites} rewrites | {self.cliches} clichés caught")

metrics = Metrics()

# ================================================================================
# 🤖 LLM INTERFACE
# ================================================================================
def retry(max_retries=3):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(max_retries):
                try: return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1: raise
                    time.sleep(2 ** attempt + random.uniform(0, 1))
        return wrapper
    return decorator

@retry()
def llm(prompt: str, system: str = None, temp: float = 0.7, max_tok: int = 2000) -> str:
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": prompt})
    
    t0 = time.time()
    r = client.chat.completions.create(model=MODEL, messages=messages, temperature=temp, max_tokens=max_tok)
    metrics.log((time.time() - t0) * 1000)
    
    return sanitize(r.choices[0].message.content)

# ================================================================================
# 📖 KNOWLEDGE BASE - Transformation Framework
# ================================================================================
KB = {
    "title": "Strange Attractors",
    "subtitle": "A Tragedy in Two Weeks",
    
    "transformation": {
        "setting": ("Verona", "Silicon Valley 2035"),
        "families": ("Montagues/Capulets", "Prometheus AI/Athena Labs"),
        "feud": ("Blood grudge", "AI safety philosophy war"),
        "stakes": ("Honor", "$50B ARIA contract"),
        "violence": ("Swords", "Data leaks, career destruction"),
    },
    
    "characters": {
        "ryan": {
            "name": "Ryan Montague-Chen", "age": 26,
            "role": "Prometheus AI researcher",
            "voice": "Poetic, quotes Neruda/Rumi, emergence metaphors, earnest"
        },
        "julia": {
            "name": "Julia Okonkwo-Capulet", "age": 27,
            "role": "Athena Labs alignment lead",
            "voice": "Sharp, technical metaphors, Camus references, guarded"
        }
    },
    
    "scenes": [
        {"num": 1, "act": 1, "name": "The Feud", "day": "Day 1", "words": 550,
         "what": "AI conference. Prometheus vs Athena clash. Ryan and Julia notice each other.",
         "emotion": "Hatred that's also fascination"},
        
        {"num": 2, "act": 1, "name": "The Meeting", "day": "Day 1 evening", "words": 650,
         "what": "Bar. They meet without knowing identities. Debate consciousness. Recognition shock.",
         "emotion": "Attraction through intellect", "chat": True,
         "special": "Ryan quotes Neruda. Julia references Camus."},
        
        {"num": 3, "act": 2, "name": "The Balcony", "day": "Day 3, 2 AM", "words": 650,
         "what": "Secret video call. Julia on balcony, Ryan in car. They choose each other.",
         "emotion": "Intimacy, stolen moments", "chat": True},
        
        {"num": 4, "act": 2, "name": "The Plan", "day": "Day 5", "words": 450,
         "what": "Dr. Kim proposes joint collaboration. Fragile hope.",
         "emotion": "Conspiracy excitement"},
        
        {"num": 5, "act": 3, "name": "The Breach", "day": "Day 8", "words": 600,
         "what": "Tyler discovers them. Leaks Marcus's therapy records. Marcus destroyed. Ryan retaliates.",
         "emotion": "Everything breaks. Information warfare.",
         "special": "NO physical violence. Violence is data."},
        
        {"num": 6, "act": 3, "name": "The Banishment", "day": "Day 9", "words": 500,
         "what": "Ryan fired, blacklisted. Julia confined, monitored. Cannot reach each other.",
         "emotion": "Walls closing in", "chat": True},
        
        {"num": 7, "act": 4, "name": "The Ruse", "day": "Day 11", "words": 500,
         "what": "Julia accepts fake engagement to Preston. Cover for leaking everything. Goes dark.",
         "emotion": "Sacrifice, gears toward disaster"},
        
        {"num": 8, "act": 5, "name": "The Lost Message", "day": "Day 12", "words": 450,
         "what": "Kim's message intercepted. Ryan sees only engagement news. Thinks betrayal.",
         "emotion": "Miscommunication as tragedy"},
        
        {"num": 9, "act": 5, "name": "The Release", "day": "Day 13", "words": 650,
         "what": "Ryan leaks Prometheus. Julia leaks Athena. Same idea, independently. They find each other.",
         "emotion": "Pyrrhic victory"},
        
        {"num": 10, "act": 5, "name": "The Aftermath", "day": "Day 14", "words": 500,
         "what": "ARIA cancelled. Companies collapse. Was it worth it? Unanswered.",
         "emotion": "Ambiguous catharsis"}
    ]
}

# ================================================================================
# ✍️ PROMPTS
# ================================================================================
SYSTEM = """You write literary fiction. Modern Romeo & Juliet in AI labs, 2035.

RULES:
1. SHOW don't tell: "Her fingers paused over delete" not "she hesitated"
2. SPECIFIC details: "The coffee had skinned over" not "cold coffee"
3. SUBTEXT: Characters don't say what they mean
4. NO clichés: eyes locked, heart pounded, suddenly, the air was heavy
5. DISTINCT voices: Ryan=poetic, Julia=technical/sharp

Write clean prose. No headers. Start immediately."""

CHAT_SYSTEM = """Write Signal chat logs. Forbidden lovers, both brilliant.
- 6-8 messages
- Intimacy through SUBTEXT
- Technical flirtation
- End unresolved

BAD: "Hey where are you?" / "Running late"
GOOD: "Still thinking about strange attractors" / "The mathematical kind or us?"
"""

# ================================================================================
# 🎬 GENERATION
# ================================================================================
def generate_scene(s: dict, context: str) -> str:
    print(f"   [{s['num']}/10] {s['name']}...", end=" ", flush=True)
    
    prompt = f"""Scene {s['num']}: "{s['name']}" ({s['day']})

WHAT: {s['what']}
EMOTION: {s['emotion']}
{f"SPECIAL: {s['special']}" if s.get('special') else ""}

CONTEXT: {context[:300] if context else "Opening scene."}

VOICES:
- Ryan: {KB['characters']['ryan']['voice']}
- Julia: {KB['characters']['julia']['voice']}

Write {s['words']} words. End with image/gesture, not summary."""

    scene = llm(prompt, SYSTEM, temp=0.8, max_tok=s['words'] * 2)
    
    # Quality control
    cliches = find_cliches(scene)
    if cliches:
        print(f"[fix {len(cliches)}]", end=" ", flush=True)
        metrics.cliches += len(cliches)
        metrics.rewrites += 1
        scene = fix_cliches(scene, cliches)
    
    print(f"✓ {len(scene.split())}w")
    return scene

def fix_cliches(scene: str, cliches: List[str]) -> str:
    prompt = f"""REWRITE to remove these clichés:
{chr(10).join(f'• "{c}"' for c in cliches[:6])}

REPLACEMENTS:
- "eyes locked/met" → describe what they NOTICE
- "heart pounded" → show HANDS, BREATHING
- "suddenly" → just describe what happens

SCENE:
{scene}

Return ONLY the fixed scene."""
    return llm(prompt, temp=0.5, max_tok=len(scene.split()) * 2)

def generate_chat(context: str) -> str:
    return llm(f"Context: {context[:200]}\n\nWrite 6 Signal messages.", CHAT_SYSTEM, temp=0.85, max_tok=400)

# ================================================================================
# 📚 ASSEMBLY
# ================================================================================
def assemble(scenes: List[str], chats: List[dict]) -> str:
    story = f"""# {KB['title']}

*{KB['subtitle']}*

*A modern reimagining of Shakespeare's Romeo and Juliet*

---

**Timeline**: 14 days until the ARIA contract—$50 billion to shape AI's future.

**Ryan Montague-Chen** — 26. Prometheus AI. Quotes poetry. Falls in love like solving a proof.

**Julia Okonkwo-Capulet** — 27. Athena Labs. Sharp wit. Falls in love like a system crash.

---

"""
    
    for i, s in enumerate(KB['scenes']):
        story += f"## Act {s['act']}: {s['name']}\n### {s['day']}\n\n{scenes[i]}\n\n"
        for c in chats:
            if c['after'] == s['num']:
                story += f"---\n\n*[Signal — Deleted]*\n\n```\n{c['content']}\n```\n\n"
        story += "---\n\n"
    
    story += """## Epilogue

The ARIA contract was cancelled. Both companies bankrupted within months.

Dr. Kim teaches community college in Oregon. He doesn't talk about AI anymore. Marcus moved to New Zealand. Tyler was promoted—defense contractor. He sleeps fine.

Ryan and Julia were charged with espionage. Charges dropped eighteen months later.

They live in Oakland now. Small apartment. He teaches Python to teenagers. She consults for AI safety nonprofits under a different name.

Sometimes, late at night, one starts to say something. The other waits.

The words never come.

They changed the world. It cost everything.

Was it worth it?

---

*"For never was a story of more woe / Than this of Juliet and her Romeo."*

**THE END**
"""
    return story

# ================================================================================
# 🚀 MAIN
# ================================================================================
def run():
    print("═" * 60)
    print("🎭 NARRATIVE TRANSFORMATION ENGINE")
    print("═" * 60)
    print("   Romeo & Juliet → AI Labs, 2035")
    print("═" * 60)
    
    print("\n🔌 Testing API...", end=" ")
    try:
        test = llm("Say: Ready", temp=0.1, max_tok=10)
        print(f"✓ {test.strip()}")
    except Exception as e:
        print(f"✗ {e}")
        return None
    
    print("\n✍️ Generating:\n")
    scenes, chats, context = [], [], ""
    
    for s in KB['scenes']:
        scene = generate_scene(s, context)
        scenes.append(scene)
        context += f" {s['name']}: {s['what'][:50]}."
        
        if s.get('chat'):
            print(f"      💬 Chat...", end=" ", flush=True)
            chats.append({"after": s['num'], "content": generate_chat(scene[:300])})
            print("✓")
    
    print("\n📚 Assembling...")
    story = assemble(scenes, chats)
    
    words = len(story.split())
    print(f"\n   Words: {words:,} | Pages: ~{words//250}")
    metrics.summary()
    
    with open("strange_attractors.md", "w") as f:
        f.write(story)
    print("\n✅ Saved: strange_attractors.md")
    
    return story

# ================================================================================
# RUN
# ================================================================================
if __name__ == "__main__":
    story = run()
    if story: print("\n📖 PREVIEW:\n" + story[:1500])

# Colab auto-run
try:
    get_ipython()
    story = run()
except NameError:
    pass