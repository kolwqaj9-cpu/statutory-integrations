import json
def to_os(entity):
    return {'schema': 'Company', 'id': 'dd-' + str(abs(hash(entity)))[:10], 'name': entity, 'datasets': ['us_nj_procurement_sample']}
if __name__ == '__main__':
    print(json.dumps(to_os('ACME HOLDINGS LLC')))
