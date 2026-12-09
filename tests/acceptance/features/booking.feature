Feature: Movie Ticket Booking
  As a cinema customer
  I want to book tickets for a movie
  So that I have a guaranteed seat, as long as the cinema's booking rules are met

  # ---------- Successful scenarios ----------

  # Rules 1, 2, 4
  Scenario: Adult customer books tickets successfully
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books 2 tickets
    Then the booking is successful
    And 2 tickets are booked
    And 18 seats remain available

  # Rule 1 boundary: 13 is the minimum allowed age
  Scenario: Customer who is exactly 13 can book
    Given a movie has 10 available seats
    And a customer is 13 years old
    When the customer books 1 tickets
    Then the booking is successful
    And 9 seats remain available

  # Rules 3, 4 boundary: booking every remaining seat
  Scenario: Booking all remaining seats sells out the movie
    Given a movie has 5 available seats
    And a customer is 30 years old
    When the customer books 5 tickets
    Then the booking is successful
    And 0 seats remain available
    And the movie is sold out

  # ---------- Failure scenarios ----------

  # Rule 1
  Scenario: Underage customer cannot book
    Given a movie has 20 available seats
    And a customer is 12 years old
    When the customer books 1 tickets
    Then the booking is rejected because the customer is under the minimum age
    And 20 seats remain available

  # Rule 2
  Scenario Outline: Ticket quantity must be greater than zero
    Given a movie has 20 available seats
    And a customer is 25 years old
    When the customer books <quantity> tickets
    Then the booking is rejected because the ticket quantity is not greater than zero
    And 20 seats remain available

    Examples:
      | quantity |
      | 0        |
      | -3       |

  # Rule 3
  Scenario: Customer cannot book more tickets than available seats
    Given a movie has 3 available seats
    And a customer is 25 years old
    When the customer books 5 tickets
    Then the booking is rejected because there are not enough seats available
    And 3 seats remain available

  # Rule 5
  Scenario: Sold-out movie cannot accept bookings
    Given a movie has 0 available seats
    And a customer is 25 years old
    When the customer books 1 tickets
    Then the booking is rejected because the movie is sold out
    And 0 seats remain available

  # Rules 4 + 5 together: an earlier booking sells the movie out
  Scenario: Movie sold out by an earlier booking rejects the next customer
    Given a movie has 4 available seats
    And another customer has already booked 4 tickets
    And a customer is 18 years old
    When the customer books 1 tickets
    Then the booking is rejected because the movie is sold out
    And 0 seats remain available
