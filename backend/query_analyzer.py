def analyze_query(query):
    patterns = ["OR 1=1", "UNION SELECT", "--"]
    
    for p in patterns:
        if p.lower() in query.lower():
            return False
    
    return True