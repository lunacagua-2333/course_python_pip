import csv #Modulo de python que me permite leer archivos csv

def read_csv(path):
    
    with open(path, 'r') as csvfile:
        reader = csv.reader(csvfile, delimiter = ',')
        header = next(reader)
        
        data_list = []
        
        for row in reader:    
            iterable = zip(header, row)
            
            # dictionary = (dict(list(iterable))) #Convertirlo a un diccionario directamente, teniendo en cuenta que todos los datos se convierten en str

            dictionary = {key : value for key, value in iterable}
            data_list.append(dictionary)
            
        
        return data_list
    

        
            
            
if __name__ == '__main__':
    data = read_csv('./data.csv')
    print(data)
    
    