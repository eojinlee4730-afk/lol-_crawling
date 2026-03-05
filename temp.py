# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import requests
from bs4 import BeautifulSoup

Name=""
'''
SummonerName = ""
Ranking = ""
TierUnranked = ""
LeagueType = []
Tier = []
LP = []
Wins = []
Losses = []
Ratio = []
'''
url='https://www.op.gg/summoners/kr/%EC%82%B0%EC%B1%85%ED%95%98%EB%8A%94%EB%B3%B4%EB%A6%AC-KR1'

hdr = {'Accept-Language': 'ko_KR,en;q=0.8', 'User-Agent': ('Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.70 Mobile Safari/537.36')}
req = requests.get(url, headers=hdr)
#print(req)
html = req.text
#html='''<div class="result">'''
soup = BeautifulSoup(html, 'html.parser')
#print(soup)
# 소환사 이름 크롤링
for i in soup.select('result'):
    result = i.text

soup.select("title")
ul = soup.select_one('a.href')
print(ul)
print(soup.find("div", attrs={"class":""}).get_text())
#print(result)
'''
if SummonerName != "":
    check = input(SummonerName + "님의 솔로랭크 정보가 궁금하시면 '솔랭'을, 자유랭크 정보가 궁금하시면 '자랭'을 입력해주세요: ")
    if check == '솔랭':
        if 'Unranked' in str(TierUnranked[0]):
            print("==================================")
            print(SummonerName + "님은 솔로랭크 Unranked입니다.")
            print("==================================")
        else:
            print("==================================")
            print(SummonerName + "님의 솔로랭크 정보입니다.")
            print("==================================")
            print("티어: " + Tier[0].strip('\n\t'))
            print("LP: " + LP[0])
            print("승/패: " + Wins[0] + " " + Losses[0])
            print("승률: " + Ratio[0])

    elif check == '자랭':
        if 'Unranked' in str(TierUnranked[1]):
            print("==================================")
            print(SummonerName + "님은 자유랭크 Unranked입니다.")
            print("==================================")
        else:
            print("=====================================")
            print(SummonerName + "님의 자유랭크 정보입니다.")
            print("=====================================")
            print("티어: " + Tier[1].strip('\n\t'))
            print("LP: " + LP[1])
            print("승/패: " + Wins[1] + " " + Losses[1])
            print("승률: " + Ratio[1])

    else:
        print("Error! 정확하게 입력해주세요.")
else:
    print("소환사 정보가 없습니다.")
'''