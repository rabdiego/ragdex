import json
import requests
from bs4 import BeautifulSoup
from config import DATA_DIR

WATCHED_KEYS = [
    'National №',
    'Type',
    'Species',
    'Height',
    'Weight',
    'Abilities'
]

def scrape_pokemon(name):
    url = f'https://pokemondb.net/pokedex/{name}'

    response = requests.get(url)

    if response.status_code != 200:
        raise ValueError('Invalid Pokémon name. Check spelling.')
    
    soup = BeautifulSoup(response.text, 'html.parser')

    pokemon_data = {'Name' : name.capitalize()}

    vitals_table = soup.find('table', class_='vitals-table')
    rows = vitals_table.find_all('tr')
    
    for row in rows:
        header = row.find('th').text.strip()
        if header in WATCHED_KEYS:
            match header:
                case 'National №':
                    data = row.find('td').text.strip().replace('\t', '').replace('\n', ' ')
                    pokemon_data['National Number'] = data
                case 'Type':
                    data = row.find('td').text.strip().replace('\t', '').replace('\n', ' ').split()
                    pokemon_data[header] = data
                case 'Height':
                    data = row.find('td').text.strip().replace('\t', '').replace('\n', ' ').split()[0] + 'm'
                    pokemon_data[header] = data
                case 'Weight':
                    data = row.find('td').text.strip().replace('\t', '').replace('\n', ' ').split()[0] + 'kg'
                    pokemon_data[header] = data
                case 'Abilities':
                    cells = row.find('td')
                    data = []
                    for cell in cells:
                        link = cell.find('a')
                        if link:
                            data.append(link.get_text())
                    pokemon_data[header] = data
                case _:
                    data = row.find('td').text.strip().replace('\t', '').replace('\n', ' ')
                    pokemon_data[header] = data
    
    stats_table = soup.find('div', id='dex-stats').find_next('table', class_='vitals-table')
    stats_rows = stats_table.find_all('tr')

    stats = {}
    for row in stats_rows:
        header = row.find('th').text.strip()
        val_td = row.find('td', class_='cell-num')
        if val_td:
            stats[header] = val_td.text.strip()
    
    pokemon_data['Base Stats'] = stats

    
    return pokemon_data
    

def main():
    pokemon_list_url = 'https://www.serebii.net/pokemon/nationalpokedex.shtml'
    response = requests.get(pokemon_list_url)

    pokedata = []

    if response.status_code != 200:
        raise ValueError('Couldn\'t get into Serebii right now.')
    
    soup = BeautifulSoup(response.text, 'html.parser')

    dextable = soup.find('table', class_='dextable')
    rows = dextable.find_all('tr')

    for idx, row in enumerate(rows):
        if idx >= 2:
            data = row.text.split('\n')
            if len(data) >= 8:
                name = '-'.join(data[7].lower().split()).replace('\'', '').replace('.', '').replace('♀', '-f').replace('♂', '-m').replace('é', 'e').replace(':', '')
                poke_data = scrape_pokemon(name)
                print(poke_data)
                pokedata.append(poke_data)

    with open(str(DATA_DIR / 'raw_data.jsonl'), 'w', encoding='utf-8') as f:
        for entry in pokedata:
            json_string = json.dumps(entry, ensure_ascii=False)
            f.write(json_string + '\n')


if __name__ == '__main__':
    main()
