# import openpyxl and tkinter modules
from tkinter import *
from gcancer import model 
from sklearn import model_selection
from sklearn import preprocessing
from sklearn import metrics
from sklearn.naive_bayes import GaussianNB
from sklearn import neighbors
from sklearn import naive_bayes
from sklearn import discriminant_analysis
from sklearn import linear_model
from sklearn import tree
from sklearn import ensemble
from sklearn import svm
import seaborn as sns
from sklearn.ensemble import RandomForestClassifier
import pickle
import pandas as pd

import numpy as np
import pandas as pd
import sys

import matplotlib.pyplot as plt

# globally declare wb and sheet variable  

# opening the existing excel file 


# create the sheet object




# Function to set focus (cursor)
def focus1(event):
	# set focus on the age_field box
	age_field.focus_set()


# Function to set focus
def focus2(event):
	# set focus on the somking_field box
	somking_field.focus_set()


# Function to set focus
def focus3(event):
	# set focus on the yellowfingers_field box
	yellowfingers_field.focus_set()


# Function to set focus
def focus4(event):
	# set focus on the anxiety_field box
	anxiety_field.focus_set()


# Function to set focus
def focus5(event):
	# set focus on the peerpressure_field box
	peerpressure_field.focus_set()


# Function to set focus
def focus6(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
    
def focus7(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus8(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus9(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus10(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus11(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus12(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus13(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()
def focus14(event):
	# set focus on the chornicdisease_field box
	chornicdisease_field.focus_set()


# Function for clearing the
# contents of text entry boxes
def clear():
	
	# clear the content of text entry box
	gender_field.delete(0, END)
	age_field.delete(0, END)
	somking_field.delete(0, END)
	yellowfingers_field.delete(0, END)
	anxiety_field.delete(0, END)
	peerpressure_field.delete(0, END)
	chornicdisease_field.delete(0, END)

def checkgender(g):
    if g.lower()=="m":
        return 1
    else:
        return 0
def checkyn(g):
    if g.lower()=="y":
        return 1
    else:
        return 0
        
# Function to take data from GUI
# window and write to an excel file
def insert():
	
	# if user not fill any entry
	# then print "empty input"
	if (gender_field.get() == "" and age_field.get() == "" and somking_field.get() == "" and yellowfingers_field.get() == "" and anxiety_field.get() == "" and peerpressure_field.get() == "" and fatigue_field.get() == "" and allergy_field.get() == "" and wheezing_field.get() == "" and alchohol_field.get() == "" and cougnhing_field.get() == "" and shortness_field.get() == "" and swallowing_field.get() == "" and chest_field.get() == "" and chornicdisease_field.get() == ""):
    		print("empty input")
	else:
            l=list()
            l.append(str(checkgender(gender_field.get())))
            l.append(str(age_field.get()))
            l.append(str(checkyn(somking_field.get())))
            l.append(str(checkyn(yellowfingers_field.get())))
            l.append(str(checkyn(anxiety_field.get())))
            l.append(str(checkyn(peerpressure_field.get())))
            l.append(str(checkyn(chornicdisease_field.get())))
            l.append(str(checkyn(fatigue_field.get())))
            l.append(str(checkyn(allergy_field.get())))
            l.append(str(checkyn(wheezing_field.get())))
            l.append(str(checkyn(alchohol_field.get())))
            l.append(str(checkyn(cougnhing_field.get())))
            l.append(str(checkyn(shortness_field.get())))
            l.append(str(checkyn(swallowing_field.get())))
            l.append(str(checkyn(chest_field.get())))
            print(l)
         
        
            columns1 =['GENDER', 'AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY', 'PEER_PRESSURE', 'CHRONIC DISEASE', 'FATIGUE ', 'ALLERGY ', 'WHEEZING', 'ALCOHOL CONSUMING', 'COUGHING', 'SHORTNESS OF BREATH', 'SWALLOWING DIFFICULTY', 'CHEST PAIN']
            l2=pd.DataFrame(list(zip([l[0]],[l[1]],[l[2]],[l[3]],[l[4]],[l[5]],[l[6]],[l[7]],[l[8]],[l[9]],[l[10]],[l[11]],[l[12]],[l[13]],[l[14]])),columns=columns1)
			# 1=male and 
            print(model.predict(l2))
            prd=model.predict(l2)
            sl="";
            print(prd[0])
            if prd[0]==0:
            	sl="person dosen't have any risk of lung cancer"
            else:
            	sl="person  have risk of lung cancer"
            heading.config(text=sl)
    		
    			

        
	
             

        
        
        


# Driver code

	
	# create a GUI window
root = Tk() 
	# set the background colour of GUI window
root.configure(background='gray')

	# set the title of GUI window
root.title("registration form")

	# set the configuration of GUI window
root.geometry("500x500")


	# create a Form label
heading = Label(root, text="Form", bg="yellow")


	# create a gender label
gender = Label(root, text="Gender", bg="yellow")

	# create a age label
age = Label(root, text="Age", bg="yellow")

	# create a smokingester label
smoking = Label(root, text="Smoking", bg="yellow")

	# create a Form No. label
yellowfingers = Label(root, text="Yellow Fingers", bg="yellow")

	# create a Contact No. label
anxiety = Label(root, text="Anxiety", bg="yellow")

	# create a Email id label
peerpressure = Label(root, text="Peer Pressure", bg="yellow")

	# create a chornicdisease label
chornicdisease = Label(root, text="Chronic Disease", bg="yellow")

	# create a Email id label
fatigue = Label(root, text="Fatigue", bg="yellow")

	# create a chornicdisease label
allergy = Label(root, text="Allergy", bg="yellow")
	# create a Email id label
wheezing = Label(root, text="Wheezing", bg="yellow")

	# create a chornicdisease label
alcohol = Label(root, text="Alcohol Consuming", bg="yellow")
    

	# create a Email id label
coughing = Label(root, text="Coughing", bg="yellow")

	# create a chornicdisease label
shortness = Label(root, text="Shortness of Breath", bg="yellow")
	# create a Email id label

	# create a Email id label
swallowing = Label(root, text="Swallowing Difficulty", bg="yellow")

	# create a chornicdisease label
chestpain = Label(root, text="Chest Pain", bg="yellow")
	# create a Email id label
	# grid method is used for placing
	# the widgets at respective positions
	# in table like structure .
heading.grid(row=0, column=1)
gender.grid(row=1, column=0)
age.grid(row=2, column=0)
smoking.grid(row=3, column=0)
yellowfingers.grid(row=4, column=0)
anxiety.grid(row=5, column=0)
peerpressure.grid(row=6, column=0)
chornicdisease.grid(row=7, column=0)
    

	
	
fatigue.grid(row=8, column=0)
allergy.grid(row=9, column=0)
wheezing.grid(row=10, column=0)
alcohol.grid(row=11, column=0)
coughing.grid(row=12, column=0)
shortness.grid(row=13, column=0)
# the widgets at respective positions
swallowing.grid(row=14, column=0)
        # the widgets at respective positions
chestpain.grid(row=15, column=0)

	# create a text entry box
	# for typing the information
gender_field =Entry(root) 
age_field = Entry(root)
somking_field = Entry(root)
yellowfingers_field = Entry(root)
anxiety_field = Entry(root)
peerpressure_field = Entry(root)
chornicdisease_field = Entry(root)

fatigue_field = Entry(root)
allergy_field = Entry(root)
wheezing_field = Entry(root)
alchohol_field = Entry(root)
cougnhing_field = Entry(root)
shortness_field = Entry(root)
swallowing_field = Entry(root)
chest_field = Entry(root)
	# bind method of widget is used for
	# the binding the function with the events

	# whenever the enter key is pressed
	# then call the focus1 function
gender_field.bind("<Return>", focus1)

	# whenever the enter key is pressed
	# then call the focus2 function
age_field.bind("<Return>", focus2)

	# whenever the enter key is pressed
	# then call the focus3 function
somking_field.bind("<Return>", focus3)

	# whenever the enter key is pressed
	# then call the focus4 function
yellowfingers_field.bind("<Return>", focus4)

	# whenever the enter key is pressed
	# then call the focus5 function
anxiety_field.bind("<Return>", focus5)

	# whenever the enter key is pressed
	# then call the focus6 function
peerpressure_field.bind("<Return>", focus6)

fatigue_field.bind("<Return>", focus7)
allergy_field.bind("<Return>", focus8)
wheezing_field.bind("<Return>", focus9)
alchohol_field.bind("<Return>", focus10)
cougnhing_field.bind("<Return>", focus11)
shortness_field.bind("<Return>", focus12)
swallowing_field.bind("<Return>", focus13)
chest_field.bind("<Return>", focus14)
	# grid method is used for placing
	# the widgets at respective positions
	# in table like structure .
gender_field.grid(row=1, column=1, ipadx="100")
age_field.grid(row=2, column=1, ipadx="100")
somking_field.grid(row=3, column=1, ipadx="100")
yellowfingers_field.grid(row=4, column=1, ipadx="100")
anxiety_field.grid(row=5, column=1, ipadx="100")
peerpressure_field.grid(row=6, column=1, ipadx="100")
chornicdisease_field.grid(row=7, column=1, ipadx="100")

fatigue_field.grid(row=8, column=1, ipadx="100")
allergy_field.grid(row=9, column=1, ipadx="100")
wheezing_field.grid(row=10, column=1, ipadx="100")
alchohol_field.grid(row=11, column=1, ipadx="100")
cougnhing_field.grid(row=12, column=1, ipadx="100")
shortness_field.grid(row=13, column=1, ipadx="100")
swallowing_field.grid(row=14, column=1, ipadx="100")
chest_field.grid(row=15, column=1, ipadx="100")
	# call excel function


	# create a Submit Button and place into the root window
submit = Button(root, text="Submit", fg="Black",
							bg="orange", command=insert)
submit.grid(row=16, column=1)

	# start the GUI
root.mainloop()
