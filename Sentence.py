#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Class: CS 521 - Summer 2
Date: 08.08.2024
Homework Problem# 6
Description of Problem: Create a Python class called Sentence with different methods as part of the class. 
Then, run a unit test that performs specific methods and validate using the assert command. 
"""
import string
import random

class Sentence():
    """input an English sentence to manipulate. 
    The words will be split into a list and punctuations will be cleaned"""
    def __init__ (self,
                  userinput=''):
        self.__userinput = userinput
        translator = str.maketrans('', '', string.punctuation) 
        self.__userinput = userinput.translate(translator)
        self.__userinput = self.__userinput.split()
        self.__new_word = ''
        
    def get_all_words(self):
        """Method to retrieve and copy all words in a sentence"""
        return (self.__userinput)
    
    def get_word (self, indexlocation): #loop not needed
        """Method to retrieve a specific word in a sentence defined by the index"""
        return self.__userinput[indexlocation] 
        
    def set_word (self, index, new_word): #loop not needed
        """Method to select a word in the sentence and replace with a new word"""
        self.__userinput[index] = new_word
            
    def scramble (self):
        """Scramble the words in a sentence in a random order"""
        scrambled_sentence = self.__userinput[:]
        #create a variable with a copy so original is not changed
        random.shuffle(scrambled_sentence)
        return ' '.join(scrambled_sentence)
        #.join words to make it from list to string
    
    def __repr__ (self)-> str:
        """Print the result of the sentence"""
        return ' '.join(self.__userinput)+'.'
        #corrected way to copy __repr__, no __str__
    

if __name__ == "__main__":
    ORIGINAL_SENTENCE = "Hello class CS521! This was a great class!"
    #instantiates the class with a sentence
    new_version = Sentence(ORIGINAL_SENTENCE)
    #original_sentence used as argument for new_version
    new_version.set_word(6, 'amazing')
    assert new_version.get_all_words() == ['Hello', 'class', 'CS521', 'This', 
                                           'was', 'a', 'amazing', 'class'], "Test unsuccessful"
    #set word and validates the sentence
    #don't forget () at the end of each methods
    
    print ("Sentence unit test successful")
    print (f"Original version of the sentnece: {ORIGINAL_SENTENCE}")
    print (f"Scrambled version of the sentence: {new_version.scramble()}")
    print(f"Final version of the sentence: {new_version}")

