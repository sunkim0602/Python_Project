#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Class: CS 521 - Summer 2
Date: 08.11.2024
Final Project
Description of Problem: Create a class and methods to validate the data provided \
    for searching flight data.
"""
import csv

class Validation():
    """ Pull up a data file from the Bureau of Transportations Statstics which
    includes airline flight information for a given timeframe """
    def __init__ (self, __FILE):
        self.data=[]
        self.header =[]
        self.__FILE = __FILE
        self.__load_data()
        
    def __load_data (self):
        """Open the flight data file and initiate the system to read. Then convert 
        the data to tuple so that it cannot be altered. Make sure 
        that the file can be found in folder."""
        try:
            with open(self.__FILE, "r") as flight_data:
                reader = csv.reader(flight_data)
                self.header= next(reader)
                self.data =list(reader)
                self.data = tuple (self.data)
        except FileNotFoundError:
            return ("File Error")

    
    def duplicate_check (self):
        """Check in case there are any duplicate flight information in which the 
        system should warn the programmer to make sure not to generate duplicate data"""
        try:
            self.data = [tuple(row) for row in self.data]
            list_check = set(tuple(self.data))
            if len(list_check) != len(self.data):
                raise ValueError("Duplicate flight information found")
            else:
                None
        except Exception as e:
            print(f"An error occured: {e}")
        

    def traveling_city (self, city_name):
        """Make sure the origin traveling city name is valid and exists in the file. 
        If not, reprompt the user to try again searching again."""
        for x in self.data:
            if city_name in x:
                return (f"City traveling from: {city_name}")
            
            
        print ("City name not found")
        x = input("What is the city of origin are you departing from? (city, state abr): ")
        return self.traveling_city (x)
    
    def destination_city (self, city_name):
        """Make sure the destination traveling city name is valid and exists in the file. 
        If not, reprompt the user to try again searching again."""
        for x in self.data:
            if city_name in x:
                return (f"City traveling to: {city_name}")
            
            else:
                print ("City name not found")
                city_name = input("What city would you like to travel to? (city, state abr): ")
                return self.destination_city (city_name)
        
    def __iter__ (self):
        return iter(self.data)
        
        return iter(self.data)
    def __repr__ (self)->str:
        """ print the result of data found """
        return f"Validation(file={self.__FILE}, header={self.header})"

if __name__ == "__main__":
    test = Validation("domestic_flight_data.csv")
    assert test.traveling_city ("New York, NY") == "City traveling from: New York, NY", "Test unsuccessful"
    print ("Travling city validation successful")
    assert test.destination_city ("Asheville, NC") == "City traveling to: Asheville, NC", "Test unsuccesful"
    print ("Destination city validation successful")