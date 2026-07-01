"""
plotter.py
----------------------------------

Core plotting engine
Ocean Profile Plotter
"""

import matplotlib.pyplot as plt

import settings

from models import FigureProject


class ProfilePlotter:

    def __init__(self):

        self.figure = None

        self.axes = []

    # =====================================================

    def plot(self, project: FigureProject):

        """
        Plot a FigureProject.
        """

        self.figure = plt.figure(
            figsize=(
                settings.FIGURE_WIDTH,
                settings.FIGURE_HEIGHT
            ),
            dpi=settings.FIGURE_DPI
        )

        self.axes = []

        n_panels = len(project.panels)

        if n_panels == 0:
            raise ValueError("Project contains no panels.")

        for i, panel in enumerate(project.panels):

            ax = self.figure.add_subplot(
                1,
                n_panels,
                i + 1
            )

            self.axes.append(ax)

            self.draw_panel(ax, panel)

        plt.tight_layout()

    # =====================================================

    def draw_panel(self, ax, panel):

        """
        Draw one panel.
        """

        if len(panel.axes) == 0:
            return

        axis = panel.axes[0]

        if len(axis.curves) == 0:
            return

        curve = axis.curves[0]

        ax.plot(
            curve.values,
            curve.depth,
            color=curve.color,
            linewidth=curve.linewidth,
            linestyle=curve.linestyle
        )

        ax.set_title(panel.title)

        ax.set_xlabel(axis.label)

        ax.set_ylabel(settings.DEPTH_LABEL)

        if settings.DEPTH_INVERT:
            ax.invert_yaxis()

        if settings.SHOW_GRID:
            ax.grid(True)

        # ---------- move x-axis to top ----------

        ax.xaxis.set_label_position("top")

        ax.xaxis.tick_top()

    # =====================================================

    def show(self):

        plt.show()

    # =====================================================

    def save(self, filename):

        self.figure.savefig(
            filename,
            dpi=settings.FIGURE_DPI,
            bbox_inches="tight"
        )
