from django.urls import path
from . import views

app_name = "flights"

urlpatterns = [
    path("", views.FlightListView.as_view(), name="index"),
    path("airports/", views.AirportListView.as_view(), name="airports"),
    path("passengers/", views.PassengerListView.as_view(), name="passengers"),

    path(
        "airports/create/",
        views.AirportCreateView.as_view(),
        name="airport_create",
    ),
    path(
        "airports/<int:pk>/",
        views.AirportDetailView.as_view(),
        name="airport_detail",
    ),
    path(
        "airports/<int:pk>/update/",
        views.AirportUpdateView.as_view(),
        name="airport_update",
    ),
    path(
        "airports/<int:pk>/delete/",
        views.AirportDeleteView.as_view(),
        name="airport_delete",
    ),
    path(
        "create/",
        views.FlightCreateView.as_view(),
        name="flight_create",
    ),
    path(
        "<int:pk>/",
        views.FlightDetailView.as_view(),
        name="flight_detail",
    ),
    path(
        "<int:pk>/update/",
        views.FlightUpdateView.as_view(),
        name="flight_update",
    ),
    path(
        "<int:pk>/delete/",
        views.FlightDeleteView.as_view(),
        name="flight_delete",
    ),
    path(
        "passengers/create/",
        views.PassengerCreateView.as_view(),
        name="passenger_create",
    ),
    path(
        "passengers/<int:pk>/",
        views.PassengerDetailView.as_view(),
        name="passenger_detail",
    ),
    path(
        "passengers/<int:pk>/update/",
        views.PassengerUpdateView.as_view(),
        name="passenger_update",
    ),
    path(
        "passengers/<int:pk>/delete/",
        views.PassengerDeleteView.as_view(),
        name="passenger_delete",
    ),
]