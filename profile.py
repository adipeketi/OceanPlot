"""
==========================================================
OceanPlot

Profile Class

Version : 0.7
==========================================================
"""


class Profile:

    def __init__(self):

        # Dataset information
        self.dataset_name = ""
        self.dataframe = None

        # Columns
        self.x_column = ""
        self.y_column = ""

        # Display label
        self.label = ""

        # Plot Style
        self.color = None
        self.linewidth = 1.5
        self.linestyle = "-"
        self.marker = None

    def set_dataset(self, name, dataframe):

        self.dataset_name = name
        self.dataframe = dataframe

    def set_columns(self, x_column, y_column):

        self.x_column = x_column
        self.y_column = y_column

    def set_style(

        self,
        color=None,
        linewidth=1.5,
        linestyle="-",
        marker=None

    ):

        self.color = color
        self.linewidth = linewidth
        self.linestyle = linestyle
        self.marker = marker

    def get_display_name(self):

        return f"{self.dataset_name} : {self.x_column}"
