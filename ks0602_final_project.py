#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Class: CS 521 - Summer 2
Date: 08.04.2024
Final Project
Description of Problem: Obtain user's travel itinerary information. Based on that, use the database provided in the csv file to find flights that match the criteria. 

"""

import csv
from Validation import Validation

def travel_fields (a):
    """Pull flight data from each column and match it with the header data of the file"""
    fields = ['YEAR',
              'QUARTER',
              'MONTH',
              'DAY_OF_MONTH',
              'DAY_OF_WEEK',
              'FL_DATE',
              'OP_UNIQUE_CARRIER',
              'OP_CARRIER_FL_NUM',
              'ORIGIN_CITY_NAME',
              'DEST_CITY_NAME',
              'DEP_TIME']
    
       
    travel_dataset = dict(zip(fields, a))
    return (travel_dataset)

def test (a: str):
    """Test to see if a string can be converted into an integer"""
    try:
        value = int(a)
        return value
    except ValueError:
        raise ValueError
        

def main ():
    """Prompt user to input questionaire for their travel and see if there is a match based on the available flights"""
    print ("Hello, welcome to your Travel Getaway, where we help choose the best travel itinerary for you! \nPlease follow the instructions:")
    FILE = "domestic_flight_data.csv"
    validator = Validation (FILE)
    validator.duplicate_check()
    with open(FILE, "r") as flight_data:
        reader = csv.reader (flight_data) #already in list
        first_line = flight_data.readline()
        

        while True:
            try:
                ORIGIN_CITY_NAME = input("What is the city of origin are you departing from? (city, state abr): ")
                print(validator.traveling_city (ORIGIN_CITY_NAME)) #use print to invoke the method
                DEST_CITY_NAME = input("What city would you like to travel to? (city, state abr): ")
                print (validator.destination_city (DEST_CITY_NAME))
                DAY_OF_MONTH = test(input("What is your departure date for the month of April? Please state the number of the date only in integer: "))
                
                
                matching_flights_found = False
                all_results = []
                iterator = iter(validator)
                for x in iterator:
                    result = travel_fields(x)
                    if (ORIGIN_CITY_NAME in result['ORIGIN_CITY_NAME'] and 
                        DEST_CITY_NAME in result ['DEST_CITY_NAME'] and
                        DAY_OF_MONTH == int(result['DAY_OF_MONTH'])):
                        matching_flights_found = True
                        all_results.append(result)
                                                           
                if matching_flights_found:
                    print (f"We have found matching results!: {all_results} ")
                    break
                else:
                     print("No matching flights found. Please try your search again.")
                     
                flight_data.seek(0)
                    
            except ValueError:
                print("Error. Please resubmit with a valid integer.")
    
                
if __name__ == "__main__": 
    main()