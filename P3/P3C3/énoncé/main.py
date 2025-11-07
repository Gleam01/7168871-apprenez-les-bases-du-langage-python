# Écrivez votre code ici !
# Script pour lire le contenu de notre fichier  'input.csv'
import csv

def extract(filename="input.csv"):
    data_extracted = []
    with open(filename, mode='r') as file:
        csv_reader = csv.DictReader(file)
        for line in csv_reader:
            data_extracted.append(line)

    return data_extracted


def transform(data_extracted):
    data_transformed = []
    for data in data_extracted:
        data_transformed.append({
            'nom': data['nom'],
            'salaire': int(data['heures_travaillees']) * 15
        })

    return data_transformed

def load(data, filename="output.csv"):
    with open(filename, mode='w') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerow(['nom', 'salaire'])
        for line in data:
            csv_writer.writerow([line['nom'], line['salaire']])

def main():
    data_extracted = extract()
    data_transformed = transform(data_extracted)
    load(data_transformed)

# Ne touchez pas le code ci-dessous
if __name__ == "__main__":
    main()
