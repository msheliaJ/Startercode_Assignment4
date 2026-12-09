"""Step definitions for booking.feature.

Each step is a thin translation from Gherkin text to a call on the
Application Driver. Steps never import or touch Movie, Customer or
BookingSystem directly - that is the driver's job.
"""

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

from drivers.booking_driver import BookingDriver, RejectionReason

# Bind every scenario in the feature file to this test module.
scenarios("booking.feature")


@pytest.fixture
def driver():
    """A fresh driver (and therefore a fresh application) per scenario."""
    return BookingDriver()


# ----- Given -----------------------------------------------------------------
@given(parsers.parse("a movie has {seats:d} available seats"))
def movie_with_seats(driver, seats):
    driver.a_movie_with_available_seats(seats)


@given(parsers.parse("a customer is {age:d} years old"))
def customer_with_age(driver, age):
    driver.a_customer_aged(age)


@given(parsers.parse("another customer has already booked {tickets:d} tickets"))
def earlier_booking(driver, tickets):
    driver.another_customer_has_booked(tickets)


# ----- When ------------------------------------------------------------------
@when(parsers.parse("the customer books {tickets:d} tickets"))
def customer_books(driver, tickets):
    driver.book_tickets(tickets)


# ----- Then ------------------------------------------------------------------
@then("the booking is successful")
def booking_successful(driver):
    assert driver.booking_succeeded(), f"Expected success, got rejection: {driver.rejection_reason()}"


@then(parsers.parse("the booking is rejected because {reason}"))
def booking_rejected(driver, reason):
    expected = RejectionReason(reason)  # fails loudly if the phrase is unknown
    assert not driver.booking_succeeded(), "Expected the booking to be rejected"
    assert driver.rejection_reason() is expected


@then(parsers.parse("{tickets:d} tickets are booked"))
def tickets_booked(driver, tickets):
    assert driver.tickets_booked() == tickets


@then(parsers.parse("{seats:d} seats remain available"))
def seats_remaining(driver, seats):
    assert driver.available_seats() == seats


@then("the movie is sold out")
def movie_sold_out(driver):
    assert driver.is_sold_out()
