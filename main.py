from profile import Profile
import sys

from PyQt6.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox
from ui_mainwindow import Ui_MainWindow

from file_loader import load_file
from renderers.single_axis import plot_profiles
from renderers.multi_xaxis import plot_multi_xaxis
from axis_manager import AxisManager

from validators import (
    VALID,
    WARNING,
    ERROR,
    CONTINUE,
    STOP,
    SWITCH_RENDERER,
    validate_single_axis,
    validate_multi_xaxis,
    validate_multi_panel
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Multiple datasets (future-ready)
        self.datasets = {}
        self.current_dataset = None

        # Backward compatibility
        self.df = None

        self.current_figure = None

        # Axis Manager
        self.axis_manager = AxisManager()

        # Button Connections
        self.ui.btnBrowse.clicked.connect(self.browse_file)
        self.ui.btnPlot.clicked.connect(self.generate_plot)
        self.ui.btnSave.clicked.connect(self.save_figure)
        self.ui.btnExit.clicked.connect(self.close)

        self.ui.btnAdd.clicked.connect(self.add_variable)
        self.ui.btnRemove.clicked.connect(self.remove_variable)
        self.ui.btnUp.clicked.connect(self.move_up)
        self.ui.btnDown.clicked.connect(self.move_down)

        self.ui.cmbDataset.currentIndexChanged.connect(self.change_dataset)

    def browse_file(self):

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Select Data File",
            "",
            "Data Files (*.xlsx *.csv *.txt);;All Files (*)"
        )

        if not filename:
            return

        self.ui.txtFile.setText(filename)

        try:
            self.df = load_file(filename)

            dataset_name = filename.split("/")[-1].split("\\")[-1]
            self.datasets[dataset_name] = self.df

            if self.ui.cmbDataset.findText(dataset_name) == -1:
                self.ui.cmbDataset.addItem(dataset_name)

            self.ui.cmbDataset.setCurrentText(dataset_name)
            self.current_dataset = dataset_name

            print("\nFile Loaded Successfully\n")
            print(self.df.head())

            self.populate_variable_list()
            self.populate_yaxis()

            self.axis_manager.clear()
            self.refresh_selected_list()

        except Exception as e:
            print(e)

    def change_dataset(self):

        name = self.ui.cmbDataset.currentText()
        if not name or name not in self.datasets:
            return
        self.current_dataset = name
        self.df = self.datasets[name]
        self.populate_variable_list()
        self.populate_yaxis()

    def populate_variable_list(self):

        self.ui.lstVariables.clear()

        if self.df is None:
            return

        for column in self.df.columns:
            self.ui.lstVariables.addItem(str(column))

    def populate_yaxis(self):

        self.ui.cmbYAxis.clear()

        if self.df is None:
            return

        for column in self.df.columns:
            self.ui.cmbYAxis.addItem(str(column))

    def refresh_selected_list(self):

        self.ui.lstSelected.clear()

        for profile in self.axis_manager.get_all():
            self.ui.lstSelected.addItem(profile.get_display_name())

    def add_variable(self):

        item = self.ui.lstVariables.currentItem()

        if item is None:
            return

        profile = Profile()

        profile.set_dataset(
            self.current_dataset,
            self.datasets[self.current_dataset]
        )

        profile.set_columns(
            item.text(),
            self.ui.cmbYAxis.currentText()
        )

        profile.label = item.text()

        self.axis_manager.add(profile)

        self.refresh_selected_list()

    def remove_variable(self):

        row = self.ui.lstSelected.currentRow()

        if row < 0:
            return

        self.axis_manager.remove(row)
        self.refresh_selected_list()

    def move_up(self):

        row = self.ui.lstSelected.currentRow()

        if row <= 0:
            return

        self.axis_manager.move_up(row)
        self.refresh_selected_list()
        self.ui.lstSelected.setCurrentRow(row - 1)

    def move_down(self):

        row = self.ui.lstSelected.currentRow()

        if row < 0:
            return

        self.axis_manager.move_down(row)
        self.refresh_selected_list()

        if row < self.ui.lstSelected.count() - 1:
            self.ui.lstSelected.setCurrentRow(row + 1)

    def generate_plot(self):

        profiles = self.axis_manager.get_all()

        print("\nProfiles selected for plotting:")
        for profile in profiles:
            print(profile.get_display_name())

        transparent = self.ui.chkTransparent.isChecked()

        if self.ui.rbSingleAxis.isChecked():

            status, message, action = validate_single_axis(profiles)

            if status == ERROR:

                QMessageBox.critical(
                    self,
                    "OceanPlot",
                    message
                )
                return

            elif status == WARNING:

                reply = QMessageBox.question(
                    self,
                    "OceanPlot",
                    message,
                    QMessageBox.StandardButton.Yes |
                    QMessageBox.StandardButton.No
                )

                if reply == QMessageBox.StandardButton.Yes:

                    self.ui.rbMultiXAxis.setChecked(True)

                    self.current_figure = plot_multi_xaxis(
                        profiles,
                        transparent=transparent
                    )

                return

            self.current_figure = plot_profiles(
                profiles,
                transparent=transparent
            )

        elif self.ui.rbMultiXAxis.isChecked():

            status, message, action = validate_multi_xaxis(profiles)

            if status == ERROR:
                QMessageBox.critical(self, "OceanPlot", message)
                return

            self.current_figure = plot_multi_xaxis(
                profiles,
                transparent=transparent
            )

        elif self.ui.rbMultiPanel.isChecked():

            status, message, action = validate_multi_panel(profiles)

            if status == ERROR:
                QMessageBox.critical(self, "OceanPlot", message)
                return

            QMessageBox.information(
                self,
                "OceanPlot",
                "Multi-panel renderer is under development."
            )

    def save_figure(self):

        if self.current_figure is None:
            QMessageBox.information(self,"OceanPlot","Please generate a plot first.")
            return

        filename, _ = QFileDialog.getSaveFileName(
            self,"Save Figure","",
            "PNG (*.png);;JPEG (*.jpg);;TIFF (*.tif);;PDF (*.pdf);;SVG (*.svg)"
        )
        if not filename:
            return
        transparent=self.ui.chkTransparent.isChecked()
        self.current_figure.savefig(filename,dpi=600,bbox_inches="tight",transparent=transparent)
        QMessageBox.information(self,"OceanPlot","Figure saved successfully.")


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
