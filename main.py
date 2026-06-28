from requests_html import HTMLSession
from bs4 import BeautifulSoup
from JSONParse import parse_json

json_path = "questions_id.json"
list_of_questions_id = parse_json(json_path)

END_OF_URL = '?topic_id=21'
START_OF_URL = 'https://solvit.space/questions/'

list_of_links = []

for question_id in list_of_questions_id:
    list_of_links.append(START_OF_URL + str(question_id) + END_OF_URL)

for link in list_of_links:
    print(link)







#session = HTMLSession()
#r = session.get("https://solvit.space/questions/")
#r.html.render()

#print(r.html.text)



# За этот проект я узнал как пользоваться grep
# Вспомнил как польззоваться pdb, breakpoint
# Разобрался с requests, requests_html и BeautifulSoup
# Научился работать с json

# codetags 
# TODO
# FIXME
# NOTE
# XXX

# TODO Достать из JSON id вопросов и собрать из в обычный python список.
# TODO сделать автоматическую сборрку ссылкок solvit.psace + questions_id + topic
# TODO Спарсить один вопрос
# TODO Загнать парсинг в цикл
