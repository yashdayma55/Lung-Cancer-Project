# -*- coding: utf-8 -*-


import numpy as np
import pandas as pd
import sys

import matplotlib.pyplot as plt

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

data_file = pd.read_csv("lung cancer.csv")
GENDER = "GENDER"
AGE = "AGE"
SMOKING = "SMOKING"
LUNG_CANCER = "LUNG_CANCER"
CHRONIC_DISEASE = "CHRONIC DISEASE"
data_df = pd.read_csv("lung cancer.csv")

for col in data_df.columns:
    if col != AGE:#convert each and every column data to categorial veriabe execept age
        data_df[col] = data_df[col].astype('category').cat.codes      
data_df.head(5)
#data_df.to_csv('forreference.csv')

data_df['LUNG_CANCER'].value_counts()#[162 rows x 15 columns]

# Separate the data into people without lung cancer and those with it
no_data = data_df[data_df[LUNG_CANCER] == 0]#lung_cancer not found -->0
yes_data = data_df[data_df[LUNG_CANCER] == 1]#lung_cancer found--->1

from sklearn.utils import resample

data_majority = data_df[data_df.LUNG_CANCER==1]
data_minority = data_df[data_df.LUNG_CANCER==0]
 
data_minority_upsampled = resample(data_minority, 
                                 replace=True,  
                                 n_samples=269, 
                                 random_state=4)

data = pd.concat([data_majority, data_minority_upsampled])
data['LUNG_CANCER'].value_counts()

feature_column=data_df['AGE']
new_mini=feature_column.min()
new_max=feature_column.max()
print(new_mini)
print(new_max)
#data_upsampled.to_csv('D:/upsampled.csv')

data.corr()#colinearity

matrix = np.triu(data.corr())
plt.figure(figsize = (15,10))
sns.heatmap(data.corr(), annot=True, mask=matrix)

"""## Age"""

yes_data[AGE].plot(title="Age vs. lung cancer", kind="hist")
no_data[AGE].plot(kind="hist")

"""## Smoking"""

yes_data[SMOKING].value_counts().plot(title="Smoking vs. lung cancer", kind="bar")

no_data[SMOKING].value_counts().plot(title="Non-smoking vs. lung cancer", kind="bar")

"""## Chronic Disease"""

yes_data[CHRONIC_DISEASE].value_counts().plot(title="Chronic disease vs. lung cancer", kind="bar")

no_data[CHRONIC_DISEASE].value_counts().plot(title="Chronic disease vs. lung cancer", kind="bar")

"""# Part 2: Making Predictions"""

# Separate the data into training and validation sets
data_X = data.iloc[:, 0:15]
#data_X = preprocessing.scale(data_X) # Scaling helps LinearSVC converge
data_y = data.iloc[:, 15]
train_X, test_X, train_y, test_y = model_selection.train_test_split(data_X, data_y, test_size=0.30, random_state=3)

from sklearn.naive_bayes import MultinomialNB
model = GaussianNB()
model.fit(train_X,train_y)#fit means model training
# prediction 
print(test_X)
#test_X.to_csv('file1.csv')

y_pred = model.predict(test_X)
from sklearn.metrics import accuracy_score, confusion_matrix
ac = accuracy_score(test_y, y_pred)
print(ac)
np.set_printoptions(threshold=sys.maxsize)
#print(list(y_pred))
from sklearn.neighbors import KNeighborsClassifier
knn=KNeighborsClassifier(n_neighbors=10 ) 
knn.fit(train_X,train_y)
print("Accuracy : ")
print(knn.score(train_X,train_y))

# cm = confusion_matrix(test_y, y_pred)
# # visualising the confusion matrix
# plt.figure(figsize=(15,10))
# sns.heatmap(cm, annot = True)
# # plt.show()
# l3=["M","69","1","2","2","1","1","2","1","2","2","2","2","2","2"]
# columns1 =['GENDER', 'AGE', 'SMOKING', 'YELLOW_FINGERS', 'ANXIETY', 'PEER_PRESSURE', 'CHRONIC DISEASE', 'FATIGUE ', 'ALLERGY ', 'WHEEZING', 'ALCOHOL CONSUMING', 'COUGHING', 'SHORTNESS OF BREATH', 'SWALLOWING DIFFICULTY', 'CHEST PAIN']

# l2=pd.DataFrame(list(zip(["0"],["62"],["0"],["0"],["0"],["0"],["1"],["1"],["0"],["0"],["0"],["0"],["1"],["0"],["0"])),columns=columns1)
# print(len(l3))
# # 1=male and 
# print(model.predict(l2))