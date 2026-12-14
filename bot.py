import json, re
from nltk.stem import PorterStemmer

FAQS = json.load(open("faqs.json", encoding="utf-8"))
STOP = set("a an the is are am i you your my our we do does how what can to of on for it me please when".split())
stem = PorterStemmer().stem

def words(text):
    return {stem(w) for w in re.findall(r"[a-z]+", text.lower()) if w not in STOP}

try:  # Transformer model: matches by meaning
    from sentence_transformers import SentenceTransformer, util
    model = SentenceTransformer("all-MiniLM-L6-v2")
    vectors = model.encode([f["q"] for f in FAQS], convert_to_tensor=True)
except Exception as e:
    model = None
    print("Using keyword matching:", e)

def best_match(text):
    if model:
        scores = util.cos_sim(model.encode(text, convert_to_tensor=True), vectors)[0]
        i = int(scores.argmax())
        return i if float(scores[i]) >= 0.5 else None
    w = words(text)
    scores = [len(w & words(f["q"])) / max(len(w | words(f["q"])), 1) for f in FAQS]
    i = max(range(len(FAQS)), key=scores.__getitem__)
    return i if scores[i] >= 0.25 else None

FOLLOW_UPS = {"tell me more", "more", "more details", "and then", "what else"}

def reply(text, last_topic):
    """Return (answer, topic). last_topic gives follow-ups their context."""
    clean = text.lower().strip(" ?!.")
    if clean in {"hi", "hello", "hey"}:
        return "Hello! Ask me about hours, passwords, refunds, orders or support.", last_topic
    if clean in FOLLOW_UPS and last_topic is not None:
        return FAQS[last_topic]["more"], last_topic
    i = best_match(text)
    if i is None:
        return "Sorry, I don't know that yet. Email support@example.com.", last_topic
    return FAQS[i]["a"], i
