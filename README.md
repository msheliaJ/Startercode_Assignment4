# Movie Booking System

A Python command-line app that books movie tickets and enforces a set of business rules. It is packaged with pip and covered by unit tests and Given/When/Then acceptance tests.

Built for CSCN73010 (Software Quality III: Build and Release) at Conestoga College, Assignment 4.

![Demo output showing one booking per business rule](docs/demo.png)

## Technologies

| Area | Tools |
|---|---|
| Language | Python 3.8+ (no runtime dependencies) |
| Packaging | setuptools, `pyproject.toml`, wheel and source distribution |
| Command line | argparse |
| Testing | pytest, pytest-bdd, Gherkin |

## What I built

The course supplied starter code for the booking logic. I added:

- **Packaging:** an installable package with a `movie-booking` command
- **Command line:** a demo mode, single bookings from arguments, and exit codes for success and rejection
- **Acceptance tests:** eight Given/When/Then scenarios, including boundary and sold-out cases
- **Application driver:** a layer that keeps the test steps independent of the application classes

## Quick start

```
git clone https://github.com/msheliaJ/Startercode_Assignment4.git
cd Startercode_Assignment4
pip install -e ".[test]"
movie-booking
pytest -v
```

## Business rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.

## Architecture

```mermaid
flowchart TD
    F["booking.feature<br/>Given/When/Then scenarios"] --> S["test_booking_acceptance.py<br/>step definitions"]
    S --> D["booking_driver.py<br/>application driver"]
    D --> P["movie_booking package<br/>Movie, Customer, BookingSystem"]
    U["Unit tests"] --> P
    C["cli.py<br/>movie-booking command"] --> P
```

The step definitions never import the application classes. Only the driver knows how the system is built, which method books tickets and how error messages are worded. If the implementation changes, only the driver needs updating.

## Project layout

```
pyproject.toml                  Packaging configuration (PEP 621, setuptools backend)
LICENSE
src/movie_booking/              The distributable package
    movie.py, customer.py, booking_system.py   Business logic
    cli.py                      Console entry point (movie-booking command)
    __main__.py                 Enables `python -m movie_booking`
docs/demo.png                   Demo output
drivers/booking_driver.py       Application Driver Layer (test-only, not packaged)
tests/unit/                     Unit tests
tests/acceptance/features/booking.feature      Given/When/Then scenarios (Gherkin)
tests/acceptance/test_booking_acceptance.py    Step definitions (pytest-bdd)
```

## Build and install

Run from the repository root. On Windows, use `python`; on macOS/Linux, use `python3`.

### 1. Install the build tool

```
python -m pip install --upgrade pip build
```

### 2. Build the source distribution and wheel

```
python -m build
```

This creates two files in `dist/`:

```
dist/movie_booking_system-1.0.0.tar.gz            (source distribution)
dist/movie_booking_system-1.0.0-py3-none-any.whl  (wheel)
```

List them with `dir dist` (Windows) or `ls -l dist` (macOS/Linux).

### 3. Create a clean virtual environment and install the package

Windows (PowerShell):

```
python -m venv C:\temp\clean-env
C:\temp\clean-env\Scripts\Activate.ps1
cd C:\temp
pip install <path-to-repo>\dist\movie_booking_system-1.0.0-py3-none-any.whl
```

macOS/Linux:

```
python3 -m venv /tmp/clean-env
source /tmp/clean-env/bin/activate
cd /tmp
pip install <path-to-repo>/dist/movie_booking_system-1.0.0-py3-none-any.whl
```

To test the source distribution instead, install the `.tar.gz` file the same way. pip builds it into a wheel and then installs it.

Run the install from a folder outside the repository, so Python can't import the code straight from `src/` by mistake.

### 4. Verify the installation and run the application

```
pip show movie-booking-system
movie-booking --version
movie-booking
movie-booking --title "Dune" --seats 20 --name Ana --age 25 --tickets 2
python -m movie_booking
```

Running `movie-booking` with no arguments runs a demo that triggers each business rule once. With arguments, it makes one booking. The exit code is 0 for success and 1 for a rejected booking.

### 5. Leave the environment

```
deactivate
```

## Run the tests

From the repository root, in any virtual environment:

```
pip install -e ".[test]"
pytest -v                       # all tests
pytest -v tests/acceptance      # acceptance tests only
```

`pyproject.toml` sets `pythonpath`, so a plain `pip install pytest pytest-bdd` followed by `pytest` also works without installing the package.

### Acceptance scenarios

| # | Scenario | Type | Rules |
|---|----------|------|-------|
| 1 | Adult customer books tickets successfully | Success | 1, 2, 4 |
| 2 | Customer who is exactly 13 can book | Success | 1 (boundary) |
| 3 | Booking all remaining seats sells out the movie | Success | 3, 4 |
| 4 | Underage customer cannot book | Failure | 1 |
| 5 | Ticket quantity must be greater than zero (0 and -3) | Failure | 2 |
| 6 | Customer cannot book more tickets than available seats | Failure | 3 |
| 7 | Sold-out movie cannot accept bookings | Failure | 5 |
| 8 | Movie sold out by an earlier booking rejects the next customer | Failure | 4, 5 |

## Author

Joshua Mshelia · [GitHub](https://github.com/msheliaJ)
