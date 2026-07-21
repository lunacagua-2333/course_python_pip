import matplotlib.pyplot as plt 
    

def population_by_year(data, country):
    año = data.keys()
    poblacion = data.values()
    fig , ax = plt.subplots()
    ax.bar(año, poblacion)
    ax.set_title( country , fontsize=14, fontweight='bold')
    if country not in 
    plt.savefig(f'{country}.png')
    plt.show()


def generate_pie_chart(data):# grafico de torta 
    
    new_dict = {}      
    for dictionary in data:  
        labels = dictionary['Country/Territory']
        percent = dictionary["World Population Percentage"]
        
        new_dict[labels] = float(percent)
        
        
        value = new_dict.values()
        label = new_dict.keys()
        
            
    fig, ax = plt.subplots()
    
    ax.pie(value, labels= label)
    ax.axis('equal')
    plt.savefig('pie_chart.png')
    plt.show()


if __name__ == '__main__':
    generate_pie_chart()
    
    
    

 

    # # Graficamos usando la nueva lista 'label' filtrada
    # ax.pie(value, labels=label, autopct=lambda p: '{:.1f}%'.format(p) if p >= 1.0 else '')

    

    
    
    
    
