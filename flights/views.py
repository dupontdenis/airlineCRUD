from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .models import Airport, Flight, Passenger
from .forms import AirportForm, FlightForm, PassengerForm


class FlightListView(ListView):
    model = Flight
    queryset = (
        Flight.objects
        .select_related("origin", "destination")
        .prefetch_related("passengers")
        .order_by("id")
    )


class AirportListView(ListView):
    model = Airport
    queryset = Airport.objects.order_by("city", "code")


class PassengerListView(ListView):
    model = Passenger
    queryset = (
        Passenger.objects
        .prefetch_related("flights__origin", "flights__destination")
        .order_by("name")
    )


class AirportCreateView(CreateView):
    model = Airport
    form_class = AirportForm
    success_url = reverse_lazy("flights:airports")


class AirportDetailView(DetailView):
    model = Airport


class AirportUpdateView(UpdateView):
    model = Airport
    form_class = AirportForm
    success_url = reverse_lazy("flights:airports")


class AirportDeleteView(DeleteView):
    model = Airport
    template_name = "flights/confirm_delete.html"
    success_url = reverse_lazy("flights:airports")
    extra_context = {"cancel_url": success_url}


class FlightCreateView(CreateView):
    model = Flight
    form_class = FlightForm
    success_url = reverse_lazy("flights:index")


class FlightDetailView(DetailView):
    model = Flight
    queryset = Flight.objects.select_related("origin", "destination").prefetch_related(
        "passengers"
    )


class FlightUpdateView(UpdateView):
    model = Flight
    form_class = FlightForm
    success_url = reverse_lazy("flights:index")


class FlightDeleteView(DeleteView):
    model = Flight
    template_name = "flights/confirm_delete.html"
    success_url = reverse_lazy("flights:index")
    extra_context = {"cancel_url": success_url}


class PassengerCreateView(CreateView):
    model = Passenger
    form_class = PassengerForm
    success_url = reverse_lazy("flights:passengers")


class PassengerDetailView(DetailView):
    model = Passenger
    queryset = Passenger.objects.prefetch_related(
        "flights__origin", "flights__destination"
    )


class PassengerUpdateView(UpdateView):
    model = Passenger
    form_class = PassengerForm
    success_url = reverse_lazy("flights:passengers")


class PassengerDeleteView(DeleteView):
    model = Passenger
    template_name = "flights/confirm_delete.html"
    success_url = reverse_lazy("flights:passengers")
    extra_context = {"cancel_url": success_url}