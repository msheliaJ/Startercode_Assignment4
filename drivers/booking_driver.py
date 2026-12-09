"""Application Driver Layer for the Movie Ticket Booking System.

The acceptance tests (Given/When/Then steps) talk ONLY to this driver. The
driver speaks the language of the business ("a movie with N seats", "a
customer aged N", "the booking was rejected because the movie is sold
out") and hides every implementation detail of the application:

* which classes exist and how they are constructed (Movie, Customer,
  BookingSystem),
* the name and signature of the booking method,
* the shape of the result (a dict with 'success' / 'message' keys), and
* the exact wording of error messages.

If any of those details change, only this file needs updating - the
feature file and step definitions stay the same.
"""

from enum import Enum

from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


class RejectionReason(Enum):
    """Business-level reasons a booking can be refused."""

    UNDERAGE = "the customer is under the minimum age"
    INVALID_QUANTITY = "the ticket quantity is not greater than zero"
    NOT_ENOUGH_SEATS = "there are not enough seats available"
    SOLD_OUT = "the movie is sold out"


# Translation from the application's messages to business reasons. This is
# the single place that knows the wording BookingSystem uses.
_MESSAGE_TO_REASON = {
    "Customer does not meet age requirement": RejectionReason.UNDERAGE,
    "Invalid ticket quantity": RejectionReason.INVALID_QUANTITY,
    "Not enough seats available": RejectionReason.NOT_ENOUGH_SEATS,
    "Movie sold out": RejectionReason.SOLD_OUT,
}


class BookingDriver:
    """Drives the booking application on behalf of the acceptance tests."""

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._last_result = None

    # ----- Arrange (Given) ------------------------------------------------
    def a_movie_with_available_seats(self, seats, title="Acceptance Test Movie"):
        self._movie = Movie(title, seats)

    def a_customer_aged(self, age, name="Acceptance Test Customer"):
        self._customer = Customer(name, age)

    def another_customer_has_booked(self, tickets):
        """Simulate an earlier, successful booking by a different adult."""
        other = Customer("Earlier Customer", 30)
        result = self._system.book_ticket(other, self._movie, tickets)
        if not result["success"]:
            raise AssertionError(f"Setup booking failed: {result['message']}")

    # ----- Act (When) -----------------------------------------------------
    def book_tickets(self, tickets):
        self._require_setup()
        self._last_result = self._system.book_ticket(self._customer, self._movie, tickets)

    # ----- Observe (Then) -------------------------------------------------
    def booking_succeeded(self):
        return self._result()["success"]

    def tickets_booked(self):
        return self._result().get("tickets", 0)

    def rejection_reason(self):
        result = self._result()
        if result["success"]:
            return None
        try:
            return _MESSAGE_TO_REASON[result["message"]]
        except KeyError:
            raise AssertionError(f"Unrecognised rejection message: {result['message']!r}")

    def available_seats(self):
        return self._movie.available_seats

    def is_sold_out(self):
        return self._movie.available_seats == 0

    # ----- Helpers ----------------------------------------------------------
    def _require_setup(self):
        if self._movie is None or self._customer is None:
            raise AssertionError("A movie and a customer must be set up before booking")

    def _result(self):
        if self._last_result is None:
            raise AssertionError("No booking has been attempted yet")
        return self._last_result
