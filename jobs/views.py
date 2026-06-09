from django.shortcuts import render

jobs_data = [
    {'id': 1, 'title': 'Python Developer', 'company': 'SoftServe', 'salary': '2500$', 'desc': 'Розробка backend на Django.'},
    {'id': 2, 'title': 'Frontend Developer', 'company': 'EPAM', 'salary': '2200$', 'desc': 'Створення інтерфейсів на React.'},
    {'id': 3, 'title': 'QA Engineer', 'company': 'GlobalLogic', 'salary': '1500$', 'desc': 'Ручне та автоматизоване тестування.'},
    {'id': 4, 'title': 'Data Scientist', 'company': 'Samsung', 'salary': '3000$', 'desc': 'Робота з нейромережами та аналіз даних.'},
    {'id': 5, 'title': 'DevOps Engineer', 'company': 'Luxoft', 'salary': '2800$', 'desc': 'Налаштування серверів та CI/CD процесів.'},
]

def index(request):
    return render(request, 'jobs/index.html', {'jobs': jobs_data})

def detail(request, job_id):
    job = next((item for item in jobs_data if item['id'] == job_id), None)
    return render(request, 'jobs/detail.html', {'job': job})