import csv
from django.conf import settings
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from django.urls import reverse


def index(request):
    return redirect(reverse('bus_stations'))


def bus_stations(request):
    # 1. Читаем данные из csv-файла
    stations_list = []
    # Путь к файлу берем из настроек проекта
    with open(settings.BUS_STATION_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        # Преобразуем объект reader в список словарей
        stations_list = list(reader)

    # 2. Создаем объект пагинатора. 
    # Вторым аргументом передаем количество элементов на одной странице (например, 10)
    paginator = Paginator(stations_list, 10)
    
    # 3. Получаем номер текущей страницы из GET-запроса (по умолчанию берем 1)
    page_number = request.GET.get('page', 1)
    
    # 4. Получаем объект нужной страницы
    page = paginator.get_page(page_number)

    # 5. Формируем контекст согласно заготовке
    context = {
        'bus_stations': page.object_list,  # список станций именно на текущей странице
        'page': page,                      # сам объект страницы для кнопок пагинации
    }
    
    return render(request, 'stations/index.html', context)