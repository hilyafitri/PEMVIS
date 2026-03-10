# Week2-Tugas1.py
# Nama  : Hilya Fitri
# NIM   : Isi NIM
# Kelas : Isi Kelas

import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox

class BiodataForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Form Biodata")
        self.setFixedWidth(350)

        self.nama = QLineEdit()
        self.nim = QLineEdit()
        self.kelas = QLineEdit()
        self.prodi = QLineEdit()

        btn = QPushButton("Tampilkan Data")
        btn.clicked.connect(self.tampilkan_data)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Nama"))
        layout.addWidget(self.nama)

        layout.addWidget(QLabel("NIM"))
        layout.addWidget(self.nim)

        layout.addWidget(QLabel("Kelas"))
        layout.addWidget(self.kelas)

        layout.addWidget(QLabel("Prodi"))
        layout.addWidget(self.prodi)

        layout.addWidget(btn)

        self.setLayout(layout)

        # CSS / QSS STYLE
        self.setStyleSheet("""
            QWidget {
                background-color: #f2f2f2;
                font-family: Arial;
                font-size: 13px;
            }

            QLabel {
                font-weight: bold;
                color: #333;
                margin-top: 5px;
            }

            QLineEdit {
                padding: 6px;
                border: 1px solid #ccc;
                border-radius: 5px;
                background: white;
                 color: black;
            }

            QLineEdit:focus {
                border: 1px solid #0078d7;
            }

            QPushButton {
                background-color: #0078d7;
                color: white;
                padding: 8px;
                border-radius: 6px;
                margin-top: 10px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #005fa3;
            }
        """)

    def tampilkan_data(self):
        data = f"""
Nama : {self.nama.text()}
NIM : {self.nim.text()}
Kelas : {self.kelas.text()}
Prodi : {self.prodi.text()}
"""
        QMessageBox.information(self,"Biodata",data)

app = QApplication(sys.argv)
window = BiodataForm()
window.show()
sys.exit(app.exec())