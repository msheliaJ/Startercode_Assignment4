from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem

def test_successful_booking():
    res=BookingSystem().book_ticket(Customer('John',25),Movie('The Batman',20),2)
    assert res['success']

def test_underage_customer():
    res=BookingSystem().book_ticket(Customer('Tim',10),Movie('The Batman',20),1)
    assert not res['success']

def test_zero_tickets_rejected():
    res=BookingSystem().book_ticket(Customer('Ann',30),Movie('The Batman',20),0)
    assert not res['success']

def test_more_than_available_rejected():
    movie=Movie('The Batman',3)
    res=BookingSystem().book_ticket(Customer('Ann',30),movie,5)
    assert not res['success'] and movie.available_seats==3

def test_booking_reduces_seats():
    movie=Movie('The Batman',20)
    BookingSystem().book_ticket(Customer('Ann',30),movie,2)
    assert movie.available_seats==18

def test_sold_out_rejected():
    res=BookingSystem().book_ticket(Customer('Ann',30),Movie('The Batman',0),1)
    assert not res['success'] and res['message']=='Movie sold out'
