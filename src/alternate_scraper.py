from requests.sessions import Session
from bs4 import BeautifulSoup
import csv
from azmayesh import main
# finding film pages
film_tags = []
session = Session()
res = session.get('https://www.imdb.com/chart/top/', headers={
    'User_Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.108 Safari/537.36 RuxitSynthetic/1.0 v7667280111468068207 t4951733999716571247'})
text = res.text
soup = BeautifulSoup(text, 'html.parser')
for link in soup.find_all("td", {'class': 'titleColumn'}):
    start = str(link).find("href")
    end = str(link).find("/\"")
    film_tags.append(f"https://www.imdb.com{str(link)[start + 6:end + 1]}")
# headers in a file
header = ["title", "released_year", "imdb", "voters", "rank", "genres", "actors", "directors", "budget", "country",
          "currency"]
with open("IMDB.csv", "w",newline='') as file:
    writer = csv.DictWriter(file, fieldnames=header)
    writer.writeheader()
#first table
order = f"CREATE TABLE IMDB_1 (title string,released_year int,imdb float,voters int,genres string,directors string,budget int,languages string,rank int,country string,currency string)"
main(order)
film_rank=0
title=[]
year=[]
imdb=[]
actors=[]
voters=[]
rank=[]
genres=[]
director=[]
budget=[]
country=[]
currency=[]
language=[]
for i in range(len(film_tags)):
    session = Session()
    res = session.get(film_tags[i], headers={
        'User_Agent': 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/78.0.3904.108 Safari/537.36 RuxitSynthetic/1.0 v7667280111468068207 t4951733999716571247'})
    text = res.text
    soup = BeautifulSoup(text, 'html.parser')
    #name
    for h1 in soup.find_all("h1"):
        title.append(h1.get_text().replace(",", ""))
    #year
    for year_a in soup.find_all("a",
                                {'class': 'ipc-link ipc-link--baseAlt ipc-link--inherit-color sc-8c396aa2-1 iOtMms'}):
        year.append(int(year_a.get_text()))
        break
    #rate
    for span in soup.find_all("span", {'class': 'sc-7ab21ed2-1 eUYAaq'}):
        imdb.append(float(span.get_text()))
        break
    #vote
    for div in soup.find_all("div", {'class': 'sc-7ab21ed2-3 iDwwZL'}):
        temp_voters = ""
        if div.get_text()[-1] == "M":
            temp_voters = div.get_text().replace(".", "")
            temp_voters = temp_voters[:len(temp_voters) - 1] + "00000"
        else:
            temp_voters = div.get_text()[:len(temp_voters) - 1] + "000"
        voters.append(int(temp_voters))
        break
    #rank
    rank.append(film_rank + 1)
    #genres
    for genre_div in soup.find_all("div", class_='ipc-chip-list__scroller'):
        temp_genre = ""
        for genre_a in genre_div.find_all("a", class_='sc-16ede01-3 czZWYS ipc-chip ipc-chip--on-baseAlt'):
            for genre_span in genre_a.find_all("span", class_='ipc-chip__text'):
                temp_genre += genre_span.text + "|"
        temp_genre = temp_genre[:len(temp_genre) - 1]
        genres.append(temp_genre)
    #actors
    temp_actors = ""
    for actors_a in soup.find_all("a", class_='sc-bfec09a1-1 fUguci'):
        temp_actors += actors_a.get_text() + "|"
    actors.append(temp_actors[:len(temp_actors) - 1])
    #directors
    temp_directors = ""
    for directors_l in soup.find_all("li", {"class": 'ipc-metadata-list__item'}):
        button = directors_l.find("button", class_='ipc-metadata-list-item__label ipc-metadata-list-item__label--btn')
        if button:
            if button.text == "Directors" or button.text == "Director":
                for directors_a in directors_l.find_next("a",
                                                         class_='ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link'):
                    temp_directors += directors_a.get_text() + "|"
            break

    director.append(temp_directors[:len(temp_directors) - 1])
    #budget
    temp_budget = ""
    for budget_li in soup.find_all("li", {'class': 'ipc-metadata-list__item sc-6d4f3f8c-2 byhjlB'}):
        temp_budget = budget_li.find_next("label", {'class': 'ipc-metadata-list-item__list-content-item'})
        temp_budget = temp_budget.get_text().split()
        index = 0
        for i in temp_budget:
            for j in range(len(i)):
                if i[j].isdigit():
                    temp_budget = i
                    index = j
                    break
        temp_budget = temp_budget[index:]
        temp_budget = temp_budget.replace(",", "")
        budget.append(int(temp_budget))
        break
    if not temp_budget:
        budget.append(0)
    #country
    temp_country = ""
    for country_li in soup.find_all("li", {'class': 'ipc-metadata-list__item'}):
        button = country_li.find("button")
        if button:
            if button.text == "Country of origin" or button.text == "Countries of origin":
                for country_div in country_li.find_all("div", {'class': 'ipc-metadata-list-item__content-container'}):
                    for country_a in country_div.find_all("a", {
                        'class': 'ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link'}):
                        temp_country += country_a.get_text() + "|"
    country.append(temp_country[:len(temp_country) - 1])
    # currency
    temp_budget = ""
    for budget_li in soup.find_all("li", {'class': 'ipc-metadata-list__item sc-6d4f3f8c-2 byhjlB'}):
        temp_budget = budget_li.find_next("label", {'class': 'ipc-metadata-list-item__list-content-item'})
        temp_budget = temp_budget.get_text().split()
        index = 0
        temp = temp_budget.copy()
        for i in temp:
            for j in range(len(i)):
                if i[j].isdigit():
                    temp_budget = i
                    index = j
                    break
        if temp_budget[:index]:
            currency.append(f"Currency:{temp_budget[:index]}")
        else:
            currency.append("Currency: $")
        break
    if not temp_budget:
        currency.append("NO BUDGET CURRENCY")
    #language
    temp_lan = ""
    for lan_li in soup.find_all("li", class_='ipc-metadata-list__item'):
        button = lan_li.find("button", class_='ipc-metadata-list-item__label')
        if button:
            if button.text == "Language" or button.text == "Languages":
                for lan_ul in lan_li.find_all("ul", {'class': 'ipc-inline-list ipc-inline-list--show-dividers ipc-inline-list--inline ipc-metadata-list-item__list-content base'}):
                    for lan_l in lan_ul.find_all("li", {'class': 'ipc-inline-list__item'}):
                        lan_a = lan_l.find("a", {'class': 'ipc-metadata-list-item__list-content-item ipc-metadata-list-item__list-content-item--link'})
                        temp_lan += lan_a.text + "|"
    language.append(temp_lan[:len(temp_lan) - 1])
    print(title[film_rank])
    print(year[film_rank])
    print(imdb[film_rank])
    print(voters[film_rank])
    print(genres[film_rank])
    print(director[film_rank])
    print(budget[film_rank])
    print(language[film_rank])
    print(country[film_rank])
    print(rank[film_rank])
    print(currency[film_rank])
    #updating first table
    order = 'INSERT INTO IMDB_1 VALUES '+f'("{title[film_rank]}",{year[film_rank]},{imdb[film_rank]},{voters[film_rank]},"{genres[film_rank]}","{director[film_rank]}",{budget[film_rank]},"{language[film_rank]}",{rank[film_rank]},"{country[film_rank]}","{currency[-1]}")'
    main(order)
    film_rank+=1
    print()
#second table
order = "CREATE TABLE IMDB_2 (actor string,director string,name string)"
main(order)
datas = []
for i in range(len(actors)):
    actor = actors[i].split("|")
    for j in actor:
        director = director[i].split("|")
        for k in director:
            datas.append(f'"{j}","{k}","{title[i]}"')
#updating second table
for i in range(len(datas)):
    order = f"INSERT INTO IMDB_2 VALUES ({datas[i]})"
    main(order)