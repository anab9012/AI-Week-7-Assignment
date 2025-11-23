import sys
import numpy  as np
import pandas as pd
from aif360.metrics import BinaryLabelDatasetMetric
from aif360.algorithms.preprocessing import Reweighing
from aif360.datasets import CompasDataset
#Set the protected and outcome definations
unpriviledged_groups=[{'race':0}]
priviledged_groups=[{'race':1}]

#Load the data using AIF360 class
dataset_origin=CompasDataset(
#Favouravble outcome
favorable_classes=[0],
#The protected attribute we are auditing
protected_attribute_names=['race'],
#Defining the priviledged group
privileged_classes=[['Caucasian']],
#Defining the unpriviledged group
unpriviledged_classes=[['African-American','Hispanic','Other']]
)
#Split the data for training and testing
dataset_train, dataset_test= dataset_origin.split([0.7], shuffle=True, seed=42)
#AUDIT CODE---
#Calculating the Disparate Impact(The Ratio Check)
di= metric_orig.statistical_parity_difference()
#Calculating the Statistical Parity Difference(The Difference Check)
spd= metric_org.statistical_parity_difference()