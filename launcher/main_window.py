from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QPushButton, QStackedWidget, QLabel
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Your App Name")
        self.setMinimumSize(1024, 768)
        self.setup_ui()

    def setup_ui(self):
        # central widget is the root of everything
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # main layout splits into sidebar and content
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # sidebar for navigation
        sidebar = self.create_sidebar()
        main_layout.addWidget(sidebar)

        # stacked widget holds all your pages
        # switching pages just swaps which one is visible
        self.pages = QStackedWidget()
        self.pages.addWidget(self.create_placeholder("Games"))        # index 0
        self.pages.addWidget(self.create_placeholder("Feature Two"))  # index 1
        self.pages.addWidget(self.create_placeholder("Feature Three"))# index 2
        self.pages.addWidget(self.create_placeholder("Settings"))     # index 3
        main_layout.addWidget(self.pages)

    def create_sidebar(self):
        sidebar = QWidget()
        sidebar.setFixedWidth(200)
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)

        # nav buttons - each one switches to a page by index
        games_btn = QPushButton("Games")
        feature_two_btn = QPushButton("Feature Two")
        feature_three_btn = QPushButton("Feature Three")
        settings_btn = QPushButton("Settings")

        games_btn.clicked.connect(lambda: self.pages.setCurrentIndex(0))
        feature_two_btn.clicked.connect(lambda: self.pages.setCurrentIndex(1))
        feature_three_btn.clicked.connect(lambda: self.pages.setCurrentIndex(2))
        settings_btn.clicked.connect(lambda: self.pages.setCurrentIndex(3))

        layout.addWidget(games_btn)
        layout.addWidget(feature_two_btn)
        layout.addWidget(feature_three_btn)
        layout.addWidget(settings_btn)
        layout.addStretch() # pushes buttons to top, settings could go bottom if you want

        return sidebar

    def create_placeholder(self, name):
        # temporary stand-in for real pages while you build them out
        widget = QWidget()
        layout = QVBoxLayout(widget)
        label = QLabel(f"{name} page")
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)
        return widget