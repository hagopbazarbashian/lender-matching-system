def match_lenders(application):
    results = []

    for lender in lenders:
        reasons = []

        for rule in lender["rules"]:
            value = application.get(rule["field"])

            if value is None:
                reasons.append(f"{rule['field']} missing")
                continue

            if rule["operator"] == ">=" and value < rule["value"]:
                reasons.append(f"{rule['field']} must be >= {rule['value']}")
            elif rule["operator"] == "<=" and value > rule["value"]:
                reasons.append(f"{rule['field']} must be <= {rule['value']}")
            elif rule["operator"] == "=" and value != rule["value"]:
                reasons.append(f"{rule['field']} must equal {rule['value']}")
            elif rule["operator"] == "in" and value not in rule["value"]: 
                reasons.append(f"{rule['field']} must be one of {rule['value']}")

        if not reasons:
            results.append({
                "lender": lender["name"],
                "status": "approved"
            })
        else:
            results.append({
                "lender": lender["name"],
                "status": "rejected",
                "reasons": reasons
            })

    return results