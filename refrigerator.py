import datetime as dt

from decimal import Decimal as Dec

DATE_FORMAT = '%Y-%m-%d'

dct_1 = {}


def add(items, title, amount, expiration_date=None):
    
    if not isinstance(amount, Dec):
        amount = Dec(str(amount))
    
    if expiration_date != None:
        expiration_date = dt.datetime.strptime(expiration_date, DATE_FORMAT)
        expiration_date = expiration_date.date()
    
    if title not in items:
        items[title] = []
    
    items[title].append(dict(amount=amount,expiration_date=expiration_date))

    return items


def add_by_note(items, note):

    expiration_date = None
    
    note = note.split()
    

    try:  
        dt.datetime.strptime(note[-1], DATE_FORMAT)
        expiration_date = note[-1]
        amount = note[-2]
        title = note[:-2]
    except ValueError:
        amount = note[-1]
        title = note[:-1]  
            
    title = ' '.join(title)
    
    add(items,title,amount,expiration_date)



add_by_note(dct_1, 'Морковь 3.0 2028-02-14')
add_by_note(dct_1, 'Морковь Люкс 2.0 2026-08-12')
add_by_note(dct_1, 'Мука 1-ый сорт 4.0 2026-12-31')
add_by_note(dct_1, 'Вода 6.3') 
add_by_note(dct_1, 'Помидоры здоровые 15 2023-11-18')
add_by_note(dct_1, 'Помидоры здоровые 20 2022-11-18')
add_by_note(dct_1, 'Ананасы вкусные 22 2026-08-14')
add_by_note(dct_1, 'Грибы 1.5 2026-10-24')
add_by_note(dct_1, 'Апельсины 3.5 2026-11-17')
add_by_note(dct_1, 'Гауда 0.5 2027-01-05')
add_by_note(dct_1, 'Говядина 1.2 2029-09-23')
add_by_note(dct_1, 'Клубника 1.8 2023-03-10')
add_by_note(dct_1, 'Карп 30см 2 2025-11-28')
add_by_note(dct_1, 'Молоко 2.3 2027-07-21')
add_by_note(dct_1, 'Вода 6.3')
add_by_note(dct_1, 'Торт 1.4 2029-05-30')
add_by_note(dct_1, 'Петрушка 1.0 2025-10-16')




def find(items, needle):

    result = []
    
    for item in items.keys():
        if needle.lower() in item.lower():
            result.append(item)
        else: 
            continue

    return result



def get_amount(items, needle):
    
    product_amount = Dec('0')
    finder = find(items, needle)
    
    for product in finder:
        for counter in range(len(items[product])):
            product_amount += items[product][counter]['amount']
        
    return product_amount




def get_expired(items, in_advance_days=0):
    
    result = []
    today = dt.date.today()
    
    for product in items.keys():
        no_fresh_amount = Dec('0')
        for item in items[product]:
            exp_date = item['expiration_date']
            if exp_date != None and exp_date <= (today + dt.timedelta(days=in_advance_days)):
                no_fresh_amount += item['amount']
        if no_fresh_amount > Dec('0'):
            result.append((product, no_fresh_amount))
    
    return result


print(get_expired(dct_1,2))


print(get_amount(dct_1, 'Морковь'))

print(dct_1)