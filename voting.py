"""
Voting System

Task:
- Implement a simple voting system.
- Store candidates in a dictionary { "candidate_name": vote_count }
- Allow voters (by ID) to vote only once.
- Use *args to register multiple candidates at once.
- Use **kwargs to update candidate details like party, region.


// NOT FOR THIS ASSIGNMENT
Future OOP Extension:
- Candidate as a class.
- Voter as a class with has_voted flag.
- Election as a manager class.
"""

candidates = {}
voters = set()

def register_candidates(*args, **kwargs):
    """Register candidates with optional metadata like party, region, etc."""
    for candidate in args:
        if candidate not in candidates:
            candidates[candidate] = {
                "votes": 0,
                "details": {}
            }
    
    for candidate, details in kwargs.items():
        if candidate not in candidates:
            candidates[candidate] = {
                "votes": 0,
                "details": details
            }
        else:
            # Update candidate details
            candidates[candidate]["details"].update(details)


def cast_vote(voter_id, candidate):
    """Cast a vote if voter has not voted before."""
    if voter_id in voters:
        return f"Voter {voter_id} has already voted."
    if candidate not in candidates:
        return f"Candidate '{candidate}' not found."
    
    candidates[candidate]["votes"] += 1
    voters.add(voter_id)
    return f"Vote casted for {candidate}."

def election_result():
    """Return the winner(s) and full candidate data."""
    if not candidates:
        return {"winners": [], "candidates": candidates}
    
    max_votes = max(c["votes"] for c in candidates.values())
    winners = [name for name, c in candidates.items() if c["votes"] == max_votes]
    
    return {"winners": winners, "candidates": candidates}


register_candidates("Alice", "Bob", John={"party": "Independent", "region": "North"})
print(candidates)

print(cast_vote("V1", "Alice"))
print(cast_vote("V2", "Bob"))
print(cast_vote("V1", "John"))   # Should reject (already voted)

print(election_result())