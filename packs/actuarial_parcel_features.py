# columns: borough,block,lot,cycle,tax_class_code,building_class,zip_code,water_debt_only
def features(row):
    return {'water_only': 1 if row.get('water_debt_only') == 'Y' else 0, 'zip': row.get('zip_code')}
