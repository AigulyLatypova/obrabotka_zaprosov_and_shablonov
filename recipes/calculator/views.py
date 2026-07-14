from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

def recipe_view(request, recipe_name):
    # 1. Получаем параметр servings из GET-запроса. Если его нет, по умолчанию берем '1'
    servings = request.GET.get('servings', 1)
    
    # 2. Конвертируем строку в целое число (защита от неверного ввода)
    try:
        servings = int(servings)
    except ValueError:
        servings = 1
        
    # Защита от отрицательного количества порций
    if servings < 1:
        servings = 1

    # 3. Достаем нужный рецепт из словаря DATA (если рецепта нет, возвращаем пустой словарь)
    original_recipe = DATA.get(recipe_name, {})
    
    # 4. Создаем новый словарь для пересчитанного рецепта
    scaled_recipe = {}
    for ingredient, amount in original_recipe.items():
        # Умножаем количество на число порций: $amount \times servings$
        # Используем round, чтобы избежать артефактов вроде 0.30000000000000004
        scaled_recipe[ingredient] = round(amount * servings, 2)
        
    # 5. Формируем контекст
    context = {
        'recipe': scaled_recipe
    }
    
    # 6. Рендерим шаблон
    return render(request, 'calculator/index.html', context)