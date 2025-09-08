from django.urls import path
from . import views
from . view2 import new_views

urlpatterns = [
    path('', views.index, name='index'),
    path('data_path', views.data_path, name='data path'),
    path('new_index', new_views.new_index, name='data path'),
    path('new_data_path', new_views.new_data_path, name='data path'),
    path('html1', views.htmlPage, name='html_page1'),
    path('html2', views.htmlPage2, name='bootstrap page'),
    path('home', views.home, name='main page'),
]