import os
import qtmax

from PySide2 import QtWidgets
from pymxs import runtime as rt

from pathlib import Path
from exportCSV import export_csv

from ui_tools import (
    get_render_camera,
    get_render_output_path,
    get_output_filename,
    get_frame_range,
    commit_render_scene_dialog_if_open,
)

import qtmax

class CSVExportUI(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle("Postshot Camera Export")
        self.setMinimumWidth(350)

        layout = QtWidgets.QVBoxLayout(self)

        self.btn_update = QtWidgets.QPushButton("Update")

        self.lbl_camera = QtWidgets.QLabel("Kamera: -")
        self.lbl_output = QtWidgets.QLabel("Output file name: -")
        self.lbl_start = QtWidgets.QLabel("Start frame: 0")
        self.lbl_end = QtWidgets.QLabel("End frame: 100")

        self.btn_save = QtWidgets.QPushButton("Save CSV")

        layout.addWidget(self.btn_update)
        layout.addWidget(self.lbl_camera)
        layout.addWidget(self.lbl_output)
        layout.addWidget(self.lbl_start)
        layout.addWidget(self.lbl_end)
        layout.addSpacing(10)
        layout.addWidget(self.btn_save)

        self.btn_update.clicked.connect(self.update_from_scene)
        self.btn_save.clicked.connect(self.btn_saveCSVfile_click)

    
    def update_from_scene(self):
        commit_render_scene_dialog_if_open()

        try:
            camera = get_render_camera()

            if camera:
                self.lbl_camera.setText(f"Kamera: {camera.name}")
            else:
                self.lbl_camera.setText("Kamera: no camera")

        except Exception:
            self.lbl_camera.setText("Kamera: -")
        try:
            # Render output-fil
            output_file = get_output_filename()

            if output_file:
                self.lbl_output.setText(f"Output file name: {output_file}")
            else:
                self.lbl_output.setText("Output file name: not set")

        except Exception:
            self.lbl_output.setText("Output file name: -")
        try:
            start_frame, end_frame = get_frame_range()

            self.lbl_start.setText(
                f"Start frame: {start_frame}"
            )

            self.lbl_end.setText(
                f"End frame: {end_frame}"
            )

        except Exception:
            pass

    def btn_saveCSVfile_click(self):
        self.update_from_scene()

        start_dir = get_render_output_path()
        output_file = Path(get_output_filename())
        
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            None,
            "Save CSV file...",
            os.path.join(start_dir, f"{output_file.stem}.csv"),
            "CSV Files (*.csv)"
        )

        if filename:
            start_frame, end_frame = get_frame_range()
            cam = get_render_camera()

            print("Hoo")
            print(f"Camera: {cam}, file name: {filename}, frames: {start_frame}-{end_frame}")
            print(export_csv)
            print(type(export_csv))
            export_csv(cam, filename, start_frame, end_frame)

def show_ui():

    global _window

    try:
        if _window is not None:
            _window.close()
            _window.deleteLater()
    except Exception:
        pass

    _window = CSVExportUI(parent=qtmax.GetQMaxMainWindow())
    _window.show()

    return _window