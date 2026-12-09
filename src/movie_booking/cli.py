"""Command-line entry point for the Movie Ticket Booking System.

Installed as the ``movie-booking`` console script (see pyproject.toml) and
also runnable with ``python -m movie_booking``.

Examples::

    movie-booking                      # run the built-in demo
    movie-booking --title "Dune" --seats 20 --name Ana --age 25 --tickets 2
    movie-booking --version
"""

import argparse
import sys

from movie_booking import __version__
from movie_booking.booking_system import BookingSystem
from movie_booking.customer import Customer
from movie_booking.movie import Movie


def _print_result(customer, movie, tickets, result):
    status = "SUCCESS" if result["success"] else "REJECTED"
    print(
        f"[{status}] {customer.name} (age {customer.age}) -> "
        f"{tickets} ticket(s) for '{movie.title}': {result['message']}. "
        f"Seats left: {movie.available_seats}"
    )


def run_demo():
    """Walk through one booking for each business rule."""
    system = BookingSystem()
    movie = Movie("The Batman", 5)
    print(f"Movie Ticket Booking System v{__version__}")
    print(f"'{movie.title}' starts with {movie.available_seats} seats.\n")

    attempts = [
        (Customer("Alice", 25), 2),   # success, seats reduced (rule 4)
        (Customer("Tim", 10), 1),     # underage (rule 1)
        (Customer("Bob", 30), 0),     # invalid quantity (rule 2)
        (Customer("Cara", 40), 10),   # more than available (rule 3)
        (Customer("Dev", 13), 3),     # success, sells out the movie
        (Customer("Eve", 22), 1),     # sold out (rule 5)
    ]
    for customer, tickets in attempts:
        result = system.book_ticket(customer, movie, tickets)
        _print_result(customer, movie, tickets, result)
    return 0


def build_parser():
    parser = argparse.ArgumentParser(
        prog="movie-booking",
        description="Book movie tickets. Run with no arguments for a demo.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--title", help="Movie title")
    parser.add_argument("--seats", type=int, help="Available seats for the movie")
    parser.add_argument("--name", default="Customer", help="Customer name")
    parser.add_argument("--age", type=int, help="Customer age")
    parser.add_argument("--tickets", type=int, help="Number of tickets to book")
    return parser


def main(argv=None):
    args = build_parser().parse_args(argv)
    booking_args = (args.title, args.seats, args.age, args.tickets)

    if all(a is None for a in booking_args):
        return run_demo()
    if any(a is None for a in booking_args):
        print("error: --title, --seats, --age and --tickets must be given together", file=sys.stderr)
        return 2

    movie = Movie(args.title, args.seats)
    customer = Customer(args.name, args.age)
    result = BookingSystem().book_ticket(customer, movie, args.tickets)
    _print_result(customer, movie, args.tickets, result)
    return 0 if result["success"] else 1


if __name__ == "__main__":
    sys.exit(main())
