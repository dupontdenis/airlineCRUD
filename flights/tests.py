from django.test import TestCase
from django.urls import reverse

from .models import Airport, Flight, Passenger


class AirportCrudTests(TestCase):
    def test_airport_crud(self):
        response = self.client.post(
            reverse("flights:airport_create"),
            {"code": "JFK", "city": "New York"},
        )
        self.assertRedirects(response, reverse("flights:airports"))
        airport = Airport.objects.get(code="JFK")

        self.assertEqual(
            self.client.get(reverse("flights:airport_detail", args=[airport.pk])).status_code,
            200,
        )
        self.assertEqual(
            self.client.get(reverse("flights:airport_delete", args=[airport.pk])).status_code,
            200,
        )
        response = self.client.post(
            reverse("flights:airport_update", args=[airport.pk]),
            {"code": "LGA", "city": "New York"},
        )
        self.assertRedirects(response, reverse("flights:airports"))
        airport.refresh_from_db()
        self.assertEqual(airport.code, "LGA")

        response = self.client.post(reverse("flights:airport_delete", args=[airport.pk]))
        self.assertRedirects(response, reverse("flights:airports"))
        self.assertFalse(Airport.objects.filter(pk=airport.pk).exists())


class FlightCrudTests(TestCase):
    def test_flight_crud(self):
        origin = Airport.objects.create(code="JFK", city="New York")
        destination = Airport.objects.create(code="LAX", city="Los Angeles")
        response = self.client.post(
            reverse("flights:flight_create"),
            {"origin": origin.pk, "destination": destination.pk, "duration": 360},
        )
        self.assertRedirects(response, reverse("flights:index"))
        flight = Flight.objects.get(origin=origin, destination=destination)

        self.assertEqual(
            self.client.get(reverse("flights:flight_detail", args=[flight.pk])).status_code,
            200,
        )
        self.assertEqual(
            self.client.get(reverse("flights:flight_delete", args=[flight.pk])).status_code,
            200,
        )
        response = self.client.post(
            reverse("flights:flight_update", args=[flight.pk]),
            {"origin": origin.pk, "destination": destination.pk, "duration": 300},
        )
        self.assertRedirects(response, reverse("flights:index"))
        flight.refresh_from_db()
        self.assertEqual(flight.duration, 300)

        response = self.client.post(reverse("flights:flight_delete", args=[flight.pk]))
        self.assertRedirects(response, reverse("flights:index"))
        self.assertFalse(Flight.objects.filter(pk=flight.pk).exists())


class PassengerCrudTests(TestCase):
    def test_passenger_crud(self):
        origin = Airport.objects.create(code="JFK", city="New York")
        destination = Airport.objects.create(code="LAX", city="Los Angeles")
        flight = Flight.objects.create(
            origin=origin,
            destination=destination,
            duration=360,
        )
        response = self.client.post(
            reverse("flights:passenger_create"),
            {"name": "Ada Lovelace", "flights": [flight.pk]},
        )
        self.assertRedirects(response, reverse("flights:passengers"))
        passenger = Passenger.objects.get(name="Ada Lovelace")
        self.assertQuerySetEqual(passenger.flights.all(), [flight])

        self.assertEqual(
            self.client.get(
                reverse("flights:passenger_detail", args=[passenger.pk])
            ).status_code,
            200,
        )
        self.assertEqual(
            self.client.get(
                reverse("flights:passenger_delete", args=[passenger.pk])
            ).status_code,
            200,
        )
        response = self.client.post(
            reverse("flights:passenger_update", args=[passenger.pk]),
            {"name": "Ada King", "flights": []},
        )
        self.assertRedirects(response, reverse("flights:passengers"))
        passenger.refresh_from_db()
        self.assertEqual(passenger.name, "Ada King")
        self.assertFalse(passenger.flights.exists())

        response = self.client.post(
            reverse("flights:passenger_delete", args=[passenger.pk])
        )
        self.assertRedirects(response, reverse("flights:passengers"))
        self.assertFalse(Passenger.objects.filter(pk=passenger.pk).exists())
