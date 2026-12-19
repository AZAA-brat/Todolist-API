from django.urls import path
from .views import CategoriesList, CategoriesDetail, TasksList, TasksDetail, TaskSummary, TaskDaily
urlpatterns = [
    path("categories/", CategoriesList.as_view()),
    path("categories/<int:pk>/", CategoriesDetail.as_view()),
    path("tasks/", TasksList.as_view()),
    path("tasks/<int:pk>/", TasksDetail.as_view()),
    path("stats/summary/", TaskSummary.as_view()),
    path("stats/daily/", TaskDaily.as_view())
]
