import re 
import csv

#task1
with open('task1-ru.txt', encoding='utf-8') as file_task1:
    text_file1 = file_task1.read()

LINE1 = r'\b[а-яА-Я]+(?:-[а-яА-Я]+)+\b|[а-яА-Я]+-\s*и\s*[а-яА-Я]+|\d+-\d+'
result1 = re.findall(LINE1, text_file1)
LINE2 = r'\(.*?\)'
result2 = re.findall(LINE2, text_file1)
print(set(result1))
print(set(result2))

#task2
with open('task2.html', encoding='utf-8') as file_task2:
    text_file2 = file_task2.read()

LINE3 = r'https?://[a-zA-Z0-9.-]+\.com(?:/[a-zA-Z0-9/._?=&%-]*)?'
result3 = re.findall(LINE3, text_file2)
print(set(result3))


#task3
with open('task3.txt') as file_task3:
    text_file3 = file_task3.read()



ID_PATTERN = r'\d+'
EMAIL_PATTERN = r'[\w\.-]+@[\w\.-]+\.\w+'
DATE_PATTERN = r'\d{4}[./-]\d{1,2}[./-]\d{1,2}|\d{1,2}[./-]\d{1,2}[./-]\d{4}'
SITE_PATTERN = r'https?://[^\s]+|www\.[^\s]+'
SURNAME_PATTERN = r'\b[A-ZА-Я][a-zа-я]+\b'

lines_file3 = text_file3.split()
results = []

for i in range(0, len(lines_file3), 5):
    user_words = lines_file3[i:i+5]
    line_user = ' '.join(user_words)
    user_data = {}
    email_match = re.search(EMAIL_PATTERN, line_user)
    if email_match:
        user_data['email'] = email_match.group(0)
        line_user = line_user.replace(user_data['email'], '')
    else:
        user_data['email'] = ''
        
    date_match = re.search(DATE_PATTERN, line_user)
    if date_match:
        user_data['date'] = date_match.group(0)
        line_user = line_user.replace(user_data['date'], '')
    else:
        user_data['date'] = ''

    site_match = re.search(SITE_PATTERN, line_user)
    if site_match:
        user_data['site'] = site_match.group(0)
    else:
        user_data['site'] = ''
    
    all_numbers = re.findall(ID_PATTERN, line_user)
    for num in all_numbers:
        if num:
            user_data['id'] = num
            break
    else:
        user_data['id'] = ''

    surname_matches = re.findall(SURNAME_PATTERN, line_user)
    for surname in surname_matches:
        if '@' not in surname and '.' not in surname:
            user_data['surname'] = surname
            break
    else:
        user_data['surname'] = ''

    results.append(user_data)


with open('task3_result.csv', 'w', encoding='utf-8') as csvfile:
    HEADNAMES = ['ID', 'Surname', 'Email', 'Date', 'Site']
    writer = csv.DictWriter(csvfile, fieldnames=HEADNAMES)
    writer.writeheader()
    for user in results:
        writer.writerow({
            'ID': user.get('id', ''),
            'Surname': user.get('surname', ''),
            'Email': user.get('email', ''),
            'Date': user.get('date', ''),
            'Site': user.get('site', '')
        })