def transform(company: str) -> dict:
    import hashlib
    return {'entity': company, 'norm_sha16': hashlib.sha256(company.upper().encode()).hexdigest()[:16], 'doorbell': 'https://determinationdata.com/statutory-desk/?sku=DD-LINTER-149&gate=canary&src=maltego'}
