# Week2-Tugas3.py

import sys
from PySide6.QtWidgets import *

class Login(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")

        self.user = QLineEdit()
        self.passw = QLineEdit()
        self.passw.setEchoMode(QLineEdit.Password)

        self.showpass = QCheckBox("Show Password")
        self.showpass.stateChanged.connect(self.toggle)

        btn = QPushButton("Login")
        btn.clicked.connect(self.login)

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Username"))
        layout.addWidget(self.user)

        layout.addWidget(QLabel("Password"))
        layout.addWidget(self.passw)

        layout.addWidget(self.showpass)
        layout.addWidget(btn)

        self.setLayout(layout)

    def toggle(self):
        if self.showpass.isChecked():
            self.passw.setEchoMode(QLineEdit.Normal)
        else:
            self.passw.setEchoMode(QLineEdit.Password)

    def login(self):
        if self.user.text() == "admin" and self.passw.text() == "12345":
            QMessageBox.information(self,"Login","Login Berhasil")
        else:
            QMessageBox.warning(self,"Login","Login Gagal")

app = QApplication(sys.argv)
window = Login()
window.show()
sys.exit(app.exec())
