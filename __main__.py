import sys
from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QMainWindow, QGridLayout, QMessageBox

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('JogoDaVelha - tic-tac-toe')
        self.setFixedSize(350,350)

        self.current_player = 'X'
        self.buttons = []
        self.winning_combinations = [
            [0,1,2], [3,4,5], [6,7,8],
            [0,3,6], [1,4,7], [2,5,8],
            [0,4,8], [2,4,6]
        ]

        layout = QGridLayout()
        for i in range(9):
            
            button = QPushButton("")
            button.setFixedSize(110, 110)
            button.setStyleSheet("font-size:24px;background-color:#444444;color:#888999;")
            button.clicked.connect(lambda _, b=button, idx=i: self.handle_click(b, idx))
            self.buttons.append(button)
            layout.addWidget(button, i//3, i%3)
        
        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def handle_click(self, button, index):
        if button.text() == "":
            button.setText(self.current_player)
            if self.check_winner():
                QMessageBox.information(self, "Winner", f"Player {self.current_player} won!")
                self.reset_game()
                return
            self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        for combo in self.winning_combinations:
            texts = [self.buttons[i].text() for i in combo]
            if texts[0] != "" and texts.count(texts[0]) == 3:
                return True
        return False
    
    def reset_game(self):
        for button in self.buttons:
            button.setText("")
        self.current_player = "X"


app = QApplication(sys.argv)
window = MainWindow()
window.show()
app.exec()