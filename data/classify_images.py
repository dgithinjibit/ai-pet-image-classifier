#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#                                                                             
# PROGRAMMER: Daniel Githinji
# DATE CREATED: 17/11/2026                                 
# REVISED DATE: 30/11/2026
# PURPOSE: Create a function classify_images that uses the classifier function 
#          to create the classifier labels and then compares the classifier 
#          labels to the pet image labels. This function inputs:
#            -The Image Folder as image_dir within classify_images and function 
#             and as in_arg.dir for function call within main. 
#            -The results dictionary as results_dic within classify_images 
#             function and results for the functin call within main.
#            -The CNN model architecture as model wihtin classify_images function
#             and in_arg.arch for the function call within main. 
#           This function uses the extend function to add items to the list 
#           that's the 'value' of the results dictionary. You will be adding the
#           classifier label as the item at index 1 of the list and the comparison 
#           of the pet and classifier labels as the item at index 2 of the list.
#
##
# Imports classifier function for using CNN to classify images 
from classifier import classifier 

# TODO 3: Define classify_images function below, specifically replace the None
#       below by the function definition of the classify_images function. 
#       Notice that this function doesn't return anything because the 
#       results_dic dictionary that is passed into the function is a mutable 
#       data type so no return is needed.
# 
def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels with classifier function, compares pet labels to 
    the classifier labels, and adds the classifier label and the comparison of 
    the labels to the results dictionary using the extend function.
    """
    # Process all files in the results_dic
    for key in results_dic:
       
       # Runs classifier function to classify the images
       model_label = classifier(images_dir + key, model)

       # Processes the results: convert to lowercase and strip whitespace
       model_label = model_label.lower().strip()
              
       # Defines truth as pet image label 
       truth = results_dic[key][0]

       # If the pet image label is found within the classifier label
       if truth in model_label:
           results_dic[key].extend((model_label, 1))
       # if not found then added to results dictionary as NOT a match
       else:
           results_dic[key].extend((model_label, 0))