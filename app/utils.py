import re


def population_by_country(data, country):
    result = list(filter(lambda x: x['Country/Territory'] == country, data ))
    return result

def population_by_continent(data, continent):
    result = list(filter(lambda x: x['Continent'] == continent, data ))
    return result




def get_population(data):
    
    data_dict = {}
    for key, value in data.items():
        keys = re.findall('[0-9]+', key)
        for char in keys:
            if len(char) == 4:
                data_dict[char] = int(value)
                
    return data_dict



if __name__ == '__main__':
    get_population()

    
    