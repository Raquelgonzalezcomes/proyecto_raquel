from django.urls import path
from . import views

urlpatterns = [

    # ZONES
    path('zones/<str:action>/', views.ZonasView.as_view()),
    path('zones/<str:action>/<int:id>/', views.ZonasView.as_view()),

    # TRAILS
    path('trails/<str:action>/', views.TrailsView.as_view()),
    path('trails/<str:action>/<int:id>/', views.TrailsView.as_view()),

    # POINTS
    path('points/<str:action>/', views.PointsOfInterestView.as_view()),
    path('points/<str:action>/<int:id>/', views.PointsOfInterestView.as_view()),
]