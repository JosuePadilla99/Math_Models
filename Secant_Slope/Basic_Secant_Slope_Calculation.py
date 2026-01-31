################################################################################
# Creator: Josue Padilla
# Date: 01/30/2026
# Script name: Secant_Slope_Calculator
################################################################################

import numpy as np
import matplotlib as mp


class SlopeOfSecantLine:

    def __init__(self, func, x_coord, y_coord):
        self.func = func
        self.x_coord = x_coord
        self.y_coord = y_coord

    def gather_function_data():
        """
        -This method will be able to gather function information by way of user input. It will conduct
        the following actions:
            -Take user input and plot a graph of the function utilizing matplotlib
            -Display the graph of the user created function 
            -Return the respective x and y coordinated of the function which be used to calculate
             the necessary deltas for the slope of the secant line
        """

    def plot_new_point(x_coordinate: float, y_coordinate: float):
        """
        -This method will take user input for the x and y_coordinates and plot them on the 
        same graph as the previous function orginally entered.
        """
    
    def calculate_delta():
        """
        -This method will be able to calculate the delta between the orginal functions coordinates 
        and the new coorindates input by doing the following:
            -Take the y-coordinate of from ordered pair in the plot_new_point method and subtract that by the orignal 
            y-value in gather_function_data
            -Take the x-coordinate of from ordered pair in the plot_new_point method and subtract that by the orignal 
            x-value in gather_function_data
            -Divide the difference of ysub2 -ysub1 and xsub2 - xsub1 
            -Return the value

        """

    def plot_secant_line():
        """
        This method will be able to plot the secant line for the two points of the
        original function by conducting the following:
            -Take the slope aka the return value of method calculate_delta
            -Insert that into the equation y=mx+b 
            -Use that equation to then graph the secant line(most likely matplotlib)
            -Display the function with the graphed secant line
        """
