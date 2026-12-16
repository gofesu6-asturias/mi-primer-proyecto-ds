import csv
import copy

def upload_data(path_csv: str):
    with open(path_csv) as file:
        lector = csv.DictReader(file)
        data = list(lector)

    data_clean = copy.deepcopy(data) # a partir de aquí, si cambiamos algo en los elementos de data_clean, los de data no se verán afectados
    for product in data_clean:
        amount_clean = (float(product['price'].replace("€", "")
                         .replace(" ", "")))
        product['price'] = amount_clean
    return data_clean