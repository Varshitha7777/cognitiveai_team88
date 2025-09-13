def verify_drugs(entities, known_drugs):
    verified = []
    for drug in entities:
        if drug.lower() in [d.lower() for d in known_drugs]:
            verified.append({"drug": drug, "status": "verified"})
        else:
            verified.append({"drug": drug, "status": "unverified"})
    return verified