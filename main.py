import scraper
import cleaner
import searcher

date_str = scraper.get_date()

print('Welcome! Reading today\'s menu...')

MEALS = ['Breakfast','Lunch','Dinner']
menus = {}

for meal in MEALS:
    raw_text = scraper.get_raw_text(date_str,meal)
    menus[meal] = cleaner.clean_texts(raw_text)
#get cleaned menus for breakfast, lunch and dinner

print('Today is '+date_str)

def search_and_print(query, date_list, meals):
    for date in date_list:
        print('\nDate:', date)
        print('-' * 30)
        for meal in meals:
            raw_text = scraper.get_raw_text(date, meal)
            lines = cleaner.clean_texts(raw_text)
            matches = searcher.search_for_matches(query, lines)
            if matches:
                print('Yes, they do have '+query+' at '+meal+' :')
                print('Found items:')
                for item in matches:
                        print(' -', item)
            else:
                print('No, they do not have '+query+' at '+meal+'.')

while True:
    query = input('What are you looking for?').lower().strip()
    print('Searching Rutgers Dining Services Menu...')
    search_and_print(query, [scraper.get_date()], MEALS)

    future_search = input('Do you want search for next six days?[Y/N]').lower()
    if future_search == 'y':
        future_dates = scraper.get_next_6_days()
        search_and_print(query, future_dates, MEALS)

    yon = input('Another Search?[Y/N]').lower()
    if yon == 'n':
        break
