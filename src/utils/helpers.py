def read_csv(file_path):
    import csv
    data = []
    with open(file_path, mode='r') as file:
        reader = csv.reader(file)
        for row in reader:
            data.append(row)
    return data

def write_csv(file_path, data):
    import csv
    with open(file_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(data)

def calculate_macros(calories, protein, fat, carbs):
    return {
        'calories': calories,
        'protein': protein,
        'fat': fat,
        'carbs': carbs
    }

def validate_positive(value):
    if value < 0:
        raise ValueError("La valeur doit être positive.")
    return value