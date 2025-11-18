import requests
 
GoogleURL = 'Cсылка на опросник'
 
urlResponse = GoogleURL + '/formResponse'
urlReferer = GoogleURL + '/viewform'

form_data = {'entry.1880770051': 'Нужный ответ'
            }

user_agent = {'Referer': urlReferer,
              'User-Agent': "Mozilla/5.0 (X11; Linux i686) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/28.0.1500.52 Safari/537.36"}

r = requests.post(urlResponse, data=form_data, headers=user_agent)
print(r)
