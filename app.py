import json
## Open the JSON file of pokemon data
pokedex = open("./pokedex.json", encoding="utf8")
## create variable "data" that represents the enitre pokedex list
data = json.load(pokedex)
print(data[0])

# Create a function that will take the data from the JSON file and you will iterate through the list of pokemon and print each pokemons name.
def name(data):
    for pokemon in data:
        print(pokemon["name"])
name(data)
# Add a language choice feature and print the pokemons name based on the user input 
print("english, japanese, chinese, french")
language = input("Select a language above: ").lower()
for pokemon in data:
    if language == "english":
        print(pokemon["name"]["english"])
    elif language == "japanese":
        print(pokemon["name"]["japanese"])
    elif language == "chinese":
        print(pokemon["name"]["chinese"])
    elif language == "french":
        print(pokemon["name"]["french"])
    else:
        print("You did not type a valid language")
        language = input("Select a language above: ").lower()

# Develop a function that creates a new list of pokemon based on the type the user searched for. If no pokemon was found of that yype inform the user

def type(data):
    search = input("Search for a pokemon type: ")
    searched = []
    for pokemon in data:
        if search in pokemon["type"]:
            searched.append(search)
        if searched == []:
            print("No pokemon was found")
            search = input("Search for a pokemon type: ")
        
    for search in searched:
        print(pokemon["name"]["english"])
type(data)

#Develop a function to find all pokemon matching the name the user searched for. Ex. if "Char" return Charmander, Charmeleon and Charizard. Make the user aware if no pokemon was found. 

def get_pokemon(data):
    search_poke = input("Search for a pokemon: ")
    match = False
    for pokemon in data:
        if search_poke in pokemon["name"]:
            print(pokemon["name"]["english"])
            match = True
        else:
            match = False
            print("No pokemon was found")
            search_poke = input("Search for a pokemon: ")
get_pokemon(data)

#Based on user input, show all moves that a pokemon could learn based on their type. For example, if Charizard is fire/fyling, show all fire and flying moves. HINT import the moves.json file too!
import json
moves_file = open("./moves.json", encoding="utf8")
moves = json.load(moves_file)

def get_moves(data):
    moves_type = input("Enter a pokemon type: ")
    for type in moves:
        if moves_type in moves["type"]:


