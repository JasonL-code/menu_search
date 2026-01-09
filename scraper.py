import requests
from bs4 import BeautifulSoup

def get_date():
    from datetime import datetime
    today = datetime.today()
    date_str = today.strftime("%m/%d/%Y")
    return date_str
    #get today's date and translate

from datetime import datetime, timedelta
def get_next_6_days():
    today = datetime.today()
    return [
        (today + timedelta(days=i)).strftime("%m/%d/%Y")
        for i in range(1, 7)
    ]


def get_raw_text(date_str,meal):
    url = 'https://menuportal23.dining.rutgers.edu/foodpronet/pickmenu.aspx?'\
          'locationNum=03&locationName=Livingston+Dining+Commons&dt'\
          'date='+date_str+'&activeMeal='+meal+'&sName=Rutgers+University+Dining'\

    response = requests.get(url)
    html = response.text
    soup = BeautifulSoup(html, "html.parser")
    raw_text= soup.get_text()
    return raw_text
