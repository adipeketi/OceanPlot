"""
==========================================================
OceanPlot

Axis Manager

Version : 0.7
==========================================================
"""


class AxisManager:

    def __init__(self):

        self.profiles = []

    # ---------------------------------------------

    def add(self, profile):

        self.profiles.append(profile)

    # ---------------------------------------------

    def remove(self, index):

        if 0 <= index < len(self.profiles):

            self.profiles.pop(index)

    # ---------------------------------------------

    def move_up(self, index):

        if index > 0:

            self.profiles[index], self.profiles[index - 1] = (

                self.profiles[index - 1],
                self.profiles[index]

            )

    # ---------------------------------------------

    def move_down(self, index):

        if index < len(self.profiles) - 1:

            self.profiles[index], self.profiles[index + 1] = (

                self.profiles[index + 1],
                self.profiles[index]

            )

    # ---------------------------------------------

    def clear(self):

        self.profiles.clear()

    # ---------------------------------------------

    def get_all(self):

        return self.profiles
