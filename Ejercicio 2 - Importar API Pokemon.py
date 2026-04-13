import requests
 
def obtener_lista_pokemon():
    url = "https://pokeapi.co/api/v2/pokemon"
   
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            datos = response.json()
            
            # "results" contiene la lista de Pokémon
            lista_pokemon = datos['results']
            
            print("Lista de Pokémon:\n")
            
            for pokemon in lista_pokemon:
                print(pokemon['name'])
        
        else:
            print(f"Error: {response.status_code}")
    
    except Exception as e:
        print(f"Ocurrió un error: {e}")

# Ejecutar función
obtener_lista_pokemon()