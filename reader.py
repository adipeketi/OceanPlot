"""
reader.py
-----------------------

Reads Excel files and creates Curve objects.
"""

import pandas as pd

from models import Curve


class DataReader:

    def __init__(self):

        self.filename = ""

        self.df = None

    # ----------------------------------------------------

    def load_file(self, filename):

        """
        Load an Excel or CSV file.
        """

        self.filename = filename

        if filename.lower().endswith(".csv"):

            self.df = pd.read_csv(filename)

        elif filename.lower().endswith((".xlsx", ".xls")):

            self.df = pd.read_excel(filename)

        else:

            raise ValueError("Unsupported file format.")

    # ----------------------------------------------------

    def get_columns(self):

        """
        Return all column names.
        """

        if self.df is None:

            return []

        return list(self.df.columns)

    # ----------------------------------------------------

    def create_curve(
        self,
        depth_column,
        value_column,
        label="",
        unit="",
        color="blue"
    ):

        """
        Create a Curve object from two columns.
        """

        if self.df is None:

            raise ValueError("No file loaded.")

        if depth_column not in self.df.columns:

            raise ValueError(f"{depth_column} not found.")

        if value_column not in self.df.columns:

            raise ValueError(f"{value_column} not found.")

        data = self.df[[depth_column, value_column]].dropna()

        curve = Curve()

        curve.depth_column = depth_column

        curve.value_column = value_column

        curve.depth = data[depth_column]

        curve.values = data[value_column]

        curve.label = label

        curve.unit = unit

        curve.color = color

        return curve
