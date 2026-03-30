def generate_query(claim):
    return f"{claim} scientific evidence research"

def decompose_claim(claim):
    parts = claim.split(" and ")
    return parts if len(parts) > 1 else [claim]