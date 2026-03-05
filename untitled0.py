# -*- coding: utf-8 -*-
"""
Created on Mon Feb  3 17:06:17 2025

@author: Lee
"""

from bs4 import BeautifulSoup

# Load the HTML file
with open(r"C:\Users\Lee\Desktop\opgg2.html", "r", encoding="utf-8") as file:
    html_content = file.read()

# Parse with BeautifulSoup
soup = BeautifulSoup(html_content, "html.parser")
print(soup)
# Find all game result containers
games = soup.find_all("div", class_="Game")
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
'''
# Print extracted data
for i, game in enumerate(game_data, 1):
    print(f"Game {i}: {game}")
'''