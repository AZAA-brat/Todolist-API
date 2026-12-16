from django.urls import path
from .views import CategoriesList, CategoriesDetail, TasksList, TasksDetail
urlpatterns = [
    path("categories/", CategoriesList.as_view()),
    path("categories/<int:pk>", CategoriesDetail.as_view()),
    path("tasks/", TasksList.as_view()),
    path("tasks/<int:pk>", TasksDetail.as_view())
]
