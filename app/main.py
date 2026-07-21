import utils
import charts
import read_csv

def run():
    data = read_csv.read_csv("./data.csv")
    country = input("Ingrese el pais: ")
    lookingfor_country = utils.population_by_country(
        data, country)  

    for find_country in lookingfor_country:  
        print(len(find_country))

    year_dict = utils.get_population(find_country)
    charts.population_by_year(year_dict, country)
    
    
def population_by_continent():
    data = read_csv.read_csv("./data.csv")
    print('Continentes: ')
    print('*Africa*,', '*North America*,', '*Europe*,', '*Asia*,', '*South America*,', '*Oceania*')
    continent = input("Ingrese el continente: ")
    lookingfor_contient = utils.population_by_continent(data, continent)
    # for find_continent in lookingfor_contient:
    print(len(lookingfor_contient))
    charts.generate_pie_chart(lookingfor_contient)
    

if __name__ == "__main__":
    run()
    #population_by_continent()


