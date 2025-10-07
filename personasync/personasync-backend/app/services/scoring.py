from typing import List, Dict
import math

def cosine_similarity(a: List[float], b: List[float]) -> float:
    dot = sum(x*y for x,y in zip(a,b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(y*y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)

def personality_compatibility(p1: Dict[str, float], p2: Dict[str, float]) -> float:
    # Simple approach: higher similarity on O,C,E,A and inverse on N
    a = [p1["openness"], p1["conscientiousness"], p1["extraversion"], p1["agreeableness"], 1 - p1["neuroticism"]]
    b = [p2["openness"], p2["conscientiousness"], p2["extraversion"], p2["agreeableness"], 1 - p2["neuroticism"]]
    return (cosine_similarity(a, b) + 1) / 2  # normalize to 0..1
