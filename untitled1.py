# -*- coding: utf-8 -*-
"""
Created on Mon Feb  3 17:06:17 2025

@author: Lee
"""
import requests
from bs4 import BeautifulSoup
# Load the HTML file
url='https://www.op.gg/summoners/kr/%EC%82%B0%EC%B1%85%ED%95%98%EB%8A%94%EB%B3%B4%EB%A6%AC-KR1'

hdr = {'Accept-Language': 'ko_KR,en;q=0.8', 'User-Agent': ('Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.70 Mobile Safari/537.36')}
req = requests.get(url, headers=hdr)
#print(req)
html = req.text
#html='''<div class="result">'''
soup = BeautifulSoup(html, 'html.parser')
#print(soup.prettify())
#print(soup)
# Parse with BeautifulSoup

# Find all game result containers
games = soup.find_all("div", class_="game")
#print(games)
# Extract data from each game
game_data = []
for game in games:
    # Get win/loss result
    result = game.find("div", class_="result").text.strip()
    
    # Get game duration
    duration = game.find("div", class_="length").text.strip()
    
    # Get KDA (Kills/Deaths/Assists)
    kda = game.find("div", class_="kda").text.strip()
    
    # Get CS (Creep Score)
    cs = game.find("div", class_="cs").text.strip()
    
    # Store the extracted data
    game_data.append({
        "Result": result,
        "Duration": duration,
        "KDA": kda,
        "CS": cs
    })

# Print extracted data
for i, game in enumerate(game_data, 1):
    print(f"Game {i}: {game}")
