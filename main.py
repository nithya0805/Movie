# Online Movie Ticket Booking System
# Build a console-based Movie Ticket Booking System using Object-Oriented Programming in Python.
from randomjokesapi import showjoke
from register import username


# ---------------------------PHASE 1 – Project Planning------------------------------------------

# Task 1: Define Features
# Your system must allow users to:
# View available movies
# Select a movie
# Choose a show time
# View available seats
# Book seat(s)
# Cancel booking
# View booking history

# Task 2: Identify Required Classes
# Create the following classes:
# Movie
# Theater
# Show
# User
# Booking


# class Theater:
#     pass
#
#
# class Show:
#     pass
#
#
# class User:
#     pass
#
#
# class Booking:
#     pass


# Draw a simple class diagram before coding.

# Task 3: Create Movie Class

# Attributes: ✅

# title
# duration
# ticket_price

# Method:

# display_movie()

# What it should do:

# Print movie details
# Help users view and search a movie information

class Movie:
    def __init__(self, title, duration, ticket_price):
        self.title = title
        self.duration = duration
        self.ticket_price = ticket_price

    def display_movie(self,movie_name):
        print("Movie: ", self.title)
        print("Duration: ", self.duration)
        print("Ticket price: ", self.ticket_price)

search = input("Enter movie name: ")
movie1 = Movie("Harry Potter" , 150 , 15)
movie2 = Movie("Lion King" , 120 , 10)
movie3 = Movie("Frozen" , 80 , 7)
movie1.display_movie(search)
movie2.display_movie(search)
movie3.display_movie(search)

movies = [movie1,movie2,movie3]

# Task 4: Create Theater Class

# Attributes:

# name
# __available_seats (private)

# Example seats:
# A1 A2 A3 A4 A5
# B1 B2 B3 B4 B5
# C1 C2 C3 C4 C5

# Methods:

# get_available_seats()
# book_seat(seat_number)
# cancel_seat(seat_number)


# What it should do:
# get_available_seats()
# Return the list of seats that are still available.

# book_seat(seat_number)
# Check if seat is available.
# If available → remove it from seat list.
# If already booked → show error message.

# cancel_seat(seat_number)
# Add the seat back to available seats.

class Theater:
    def __init__(self, name):
        self.name = name
        self.seats = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "C1", "C2", "C3", "C4"]

    def get_available_seats(self):
        return self.seats

    def book_seat(self , seat_number):

        if seat_number in self.seats:
            self.seats.remove(seat_number)
            return "Seat is Available"
        else:
            return "Seat is unavailable"

    def cancel_seat(self,seat_number):
        self.seats.append(seat_number)


# -----------------------------PHASE 2 – Create Core Classes----------------------------------------


# Task 5: Create Show Class
# Attributes:
# movie (Movie object)
# show_time
# theater (Theater object)

# Method:
# display_show_details()
# What it should do:
# Print movie details
# Help user see available movies

class Show():

    def __init__(self , movie , show_time , theater):
        self.movie = movie
        self.showtime = show_time
        self.theater = theater

    def display_show_details(self):
        return "movie: " , self.movie  , "showtime: ", self.showtime , "theater: " , self.theater


# Task 6: Create User Class
# Attributes:
# name
# email
# booking_history (list)

# Method:
# view_bookings()

class User():
    def __init__(self , name , email , booking_history):
        self.name = name
        self.email = email
        self.booking_history = booking_history

    def view_bookings(self):
        return "Booking history: " , self.booking_history

# Task 7: Create Booking Class
# Attributes:
# user
# show
# seat_number
# total_price

class Booking():

    def __init__(self , user , show , seat_number , total_price):
        self.user = user
        self.show = show
        self.seat = ["A1", "A2", "A3", "A4", "B1", "B2", "B3", "B4", "C1", "C2", "C3", "C4"]
        self.totalprice = total_price

# Methods:
# confirm_booking()
# cancel_booking()

    def confirm_booking(self,seat_number):
        for i in self.seat:
            if seat_number == i:
                self.seat.remove(seat_number)
            else:
                "This seat has already been booked"
        return "Your booking has been confirmed"

    def cancel_booking(self,seat_number):
        self.seat.append(seat_number)
        return "Your booking has been cancelled"

# Seat must not be booked twice.***


# -------------------------------PHASE 3 – System Integration-----------------------------------

# Task 8: Create Menu-Driven System
# 1. View Movies
# 2. Book Ticket
# 3. Cancel Ticket
# 4. View My Bookings
# 5. Exit

# def Menu():
#
#     print("1. View Movies")
#     print("2. Book Ticket")
#     print("3. Cancel Ticket")
#     print("4. View My Bookings")
#     print("5. Exit")
#
#     num = int(input("Enter the number for your option: "))
#
#     if num == 1:
#         search = input("Enter movie name: ")
#             movie1.display_movie(search)

def Menu():
    while True:
        print("Movie Booking System")
        print("1. View Movies\n2. Book Ticket\n3. Cancel Ticket\n4. View History\n5. Exit")
        choice = input("Select an option: ")

        if choice == "1":
            for movie in movies:
                movie.display_movie()
            # Loop through a list of movie objects and call display_movie()
            pass
        elif choice == "2":
            # Logic to pick a movie, then a show, then a seat
            pass
        elif choice == "5":
            print("Goodbye!")
            break



# Task 9: Add Price Calculation
# total_price = ticket_price × number_of_seats
# (Optional: Add GST or discount)

# Task 10: Implement Cancel Booking
# Seat becomes available again
# Remove booking from user history


# ---------------------------------PHASE 4 – Apply OOP Concepts------------------------------------------

# Task 11: Apply Encapsulation
# Make seat list private
# Use getter method

# Task 12: Use Inheritance
# Create:
# Person -> User

# Task 13: Use Method Overriding
# Override at least one method.


# ----------------------------------PHASE 5 – Final Enhancements----------------------------------------

# Choose at least 2:
# Multiple seat booking
# VIP seat pricing
# Admin panel to add movies
# Store booking data in JSON
# Add proper error handling


# --------------------------------------------------------------------------------------------------------

# Must Include:
# All required classes
# Working booking and cancellation
# Encapsulation implemented
# Inheritance used
# Menu-driven interface
# Clean structured code