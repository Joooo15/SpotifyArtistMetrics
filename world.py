from dotenv import load_dotenv
import os
import requests
import json

load_dotenv()
client_id = os.getenv('ci')
client_secret = os.getenv('cs')

body = {"grant_type":"client_credentials"} #Please give me an access token for server-to-server access.
url="https://accounts.spotify.com/api/token"
postrequests = requests.post(url,data=body,auth=(client_id,client_secret))
token = postrequests.json()["access_token"]
headers = {"Authorization":f"Bearer {token}"}


artists = [
    "Taylor Swift",
    "Drake",
    "Beyoncé",
    "Ed Sheeran",
    "Adele",
    "The Weeknd",
    "Bruno Mars",
    "Kanye West",
    "Billie Eilish",
    "Rihanna",
    "Post Malone",
    "Justin Bieber",
    "Ariana Grande",
    "Lady Gaga",
    "Kendrick Lamar",
    "Shawn Mendes",
    "Dua Lipa",
    "Coldplay",
    "Imagine Dragons",
    "Halsey",
    "SZA",
    "Travis Scott",
    "Doja Cat",
    "Olivia Rodrigo",
    "Harry Styles",
    "J. Cole",
    "Bad Bunny",
    "Tyler, The Creator",
    "Miley Cyrus",
    "Lil Nas X",
    "Sam Smith",
    "Lil Uzi Vert",
    "Maroon 5",
    "Shakira",
    "Karol G",
    "Metro Boomin",
    "Future",
    "Nicki Minaj",
    "Frank Ocean",
    "The Chainsmokers",
    "21 Savage",
    "Billie Joe Armstrong",
    "Green Day",
    "Linkin Park",
    "Nirvana",
    "Eminem",
    "Snoop Dogg",
    "Jay-Z",
    "The Killers",
    "Fleetwood Mac",
    "Queen",
    "The Beatles",
    "Elton John",
    "Bruce Springsteen",
    "Metallica",
    "AC/DC",
    "Red Hot Chili Peppers",
    "U2",
    "Pearl Jam",
    "Fall Out Boy",
    "Paramore",
    "The 1975",
    "Lana Del Rey",
    "The Strokes",
    "Arctic Monkeys",
    "Gorillaz",
    "Tame Impala",
    "Childish Gambino",
    "Anderson .Paak",
    "Lil Wayne",
    "Kodak Black",
    "Juice WRLD",
    "Pop Smoke",
    "XXXTentacion",
    "Trippie Redd",
    "NAV",
    "Playboi Carti",
    "Migos",
    "DaBaby",
    "Roddy Ricch",
    "Lil Baby",
    "Gunna",
    "Offset",
    "Takeoff",
    "Ice Spice",
    "Tate McRae",
    "Jungkook",
    "BLACKPINK",
    "BTS",
    "Stray Kids",
    "TWICE",
    "Seventeen",
    "NewJeans",
    "Doobie",
    "Luke Combs",
    "Morgan Wallen",
    "Zach Bryan",
    "Chris Stapleton"
]

listOfArtists = []

for i in range(len(artists)):
    request = requests.get(f"https://api.spotify.com/v1/search?q={artists[i]}&type=artist",headers=headers)
    data = request.json()
    if (data):
        listOfArtists.append(data)
    else:
        listOfArtists.append(None)

with open("artists.json","w",encoding="utf-8") as a:
    json.dump(listOfArtists,a,indent=4)