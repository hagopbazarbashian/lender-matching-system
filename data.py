lenders = [
    {
        "name": "Lender A",
        "rules": [
            {"field": "credit_score", "operator": ">=", "value": 650},
            {"field": "revenue", "operator": ">=", "value": 50000},
            {"field": "loan_amount", "operator": "<=", "value": 100000}
            {"field": "industry", "operator": "in", "value": ["retail", "technology"]} 
        ]
    },
    {
        "name": "Lender B",
        "rules": [
            {"field": "credit_score", "operator": ">=", "value": 600},
            {"field": "loan_amount", "operator": "<=", "value": 50000}
            {"field": "industry", "operator": "in", "value": ["retail"]}   
        ]
    }
]