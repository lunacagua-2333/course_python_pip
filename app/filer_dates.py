
import re 

data = {'Rank': '36', 'CCA3': 'AFG', 
 'Country/Territory': 'Afghanistan', 
 'Capital': 'Kabul', 
 'Continent': 'Asia', 
 '2022 Population': '41128771', 
 '2020 Population': '38972230', 
 '2015 Population': '33753499',
 '2010 Population': '28189672', 
 '2000 Population': '19542982',
 '1990 Population': '10694796',
 '1980 Population': '12486631', 
 '1970 Population': '10752971',
 'Area (km²)': '652230', 
 'Density (per km²)': '63.0587', 
 'Growth Rate': '1.0257', 
 'World Population Percentage': '0.52'}

data_list = []
data_dict = {}
for key, value in data.items():
    keys = re.findall('[0-9]+', key)
    for char in keys:
        if len(char) == 4:
            data_dict[char] = int(value)
    
print(data_list)
print(data_dict)
    
    
    
        
# find_years = {key: value for key, value in data if dict(re.findall(['0-9+'], key))}

# print(only_year)






