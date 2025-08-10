import requests
from django.shortcuts import render
from decouple import config
API_KEY = config('NEWS_API_KEY')

BASE_URL = 'https://newsapi.org/v2/top-headlines'

CATEGORIES = {
    'general': 'General',
    'technology': 'Technology',
    'sports': 'Sports',
    'health': 'Health',
    'entertainment': 'Entertainment',
    'business': 'Business',
    'science': 'Science',
}

def news_home(request):
    query = request.GET.get('q', '')
    selected_category = request.GET.get('category', 'All')

    # Prepare parameters
    params = {
        'apiKey': API_KEY,
        'country': 'us',
        'pageSize': 9,  # limit to 9 articles
    }

    if query:
        params['q'] = query

    if selected_category != 'All':
        params['category'] = selected_category

    # 🔍 Make the API request
    response = requests.get(BASE_URL, params=params)
    print("Status Code:", response.status_code)
    print("JSON Response:", response.json())
    try:
        data = response.json()
    except ValueError:
        data = {'articles': []}

    # Debug print - ensure no NameError
    print("Response status:", response.status_code)
    print("Data:", data)

    articles = data.get('articles', [])

    context = {
        'news_articles': articles,
        'categories': CATEGORIES.items(),
        'query': query,
        'selected_category': selected_category,
    }

    return render(request, 'home.html', context)




