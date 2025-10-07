from typing import List, Dict, Tuple
from .scoring import personality_compatibility

def team_score(members: List[Dict]) -> float:
    # Combine pairwise personality compatibility as a simple baseline.
    if len(members) < 2:
        return 0.0
    pairs = 0
    total = 0.0
    for i in range(len(members)):
        for j in range(i+1, len(members)):
            p1 = members[i]["personality"]
            p2 = members[j]["personality"]
            total += personality_compatibility(p1, p2)
            pairs += 1
    return total / pairs if pairs else 0.0

def simple_partition(users: List[Dict], team_size: int = 4) -> List[List[Dict]]:
    # Greedy grouping: sort by a heuristic and chunk.
    # Replace with OR-Tools optimization later.
    users_sorted = sorted(users, key=lambda u: (u["personality"]["extraversion"], u["personality"]["agreeableness"]), reverse=True)
    teams = [users_sorted[i:i+team_size] for i in range(0, len(users_sorted), team_size)]
    return teams

def match_teams(users: List[Dict], team_size: int = 4) -> Dict:
    teams = simple_partition(users, team_size=team_size)
    results = []
    for idx, t in enumerate(teams, 1):
        results.append({
            "name": f"Team {idx}",
            "members": [u["name"] for u in t],
            "score": round(team_score(t), 3)
        })
    return {"teams": results}
