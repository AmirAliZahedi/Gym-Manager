class style :
    def __init__(self):
        self.STYLE ="""
            /* ==================== GLOBAL ==================== */
            QWidget {
                background-color: #141820;
                color: #e4e8f0;
                font-family: "Segoe UI", "Inter", sans-serif;
                font-size: 14px;
            }

            /* ==================== INPUT FIELDS ==================== */
            QLineEdit {
                background-color: #1c222c;
                color: #f1f5f9;
                border: 1px solid #303947;
                border-radius: 8px;
                padding: 10px 12px;
                selection-background-color: #16876a;
            }

            QLineEdit:hover {
                border: 1px solid #465568;
            }

            QLineEdit:focus {
                border: 1px solid #10b981;
                background-color: #202732;
            }

            /* ==================== BUTTONS ==================== */
            QPushButton {
                background-color: #059669;
                color: #ffffff;
                border: 1px solid #059669;
                border-radius: 8px;
                padding: 9px 18px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #10b981;
                border-color: #10b981;
            }

            QPushButton:pressed {
                background-color: #047857;
                border-color: #047857;
                padding-top: 10px;
                padding-bottom: 8px;
            }

            QPushButton:disabled {
                background-color: #29332f;
                color: #737f7b;
                border-color: #29332f;
            }

            /* Secondary button */
            QPushButton#secondary {
                background-color: #222a36;
                color: #cbd5e1;
                border: 1px solid #374151;
            }

            QPushButton#secondary:hover {
                background-color: #303b4b;
                border-color: #526176;
            }

            /* Danger button */
            QPushButton#danger {
                background-color: #991b1b;
                color: #ffffff;
                border: 1px solid #991b1b;
            }

            QPushButton#danger:hover {
                background-color: #dc2626;
                border-color: #dc2626;
            }

            /* ==================== TABLE ==================== */
            QTableWidget {
                background-color: #191e27;
                alternate-background-color: #1e2530;
                color: #dce3ed;
                border: 1px solid #303947;
                border-radius: 10px;
                gridline-color: #29313d;
                selection-background-color: #174b40;
                selection-color: #ffffff;
                outline: none;
            }

            QTableWidget::item {
                padding: 7px;
                border: none;
            }

            QTableWidget::item:hover {
                background-color: #26352f;
            }

            QTableWidget::item:selected {
                background-color: #175c4a;
                color: #ffffff;
            }

            QHeaderView {
                background-color: #141820;
            }

            QHeaderView::section {
                background-color: #202631;
                color: #9eacbd;
                border: none;
                border-bottom: 1px solid #354050;
                padding: 11px 8px;
                font-weight: 600;
            }

            QTableCornerButton::section {
                background-color: #202631;
                border: none;
            }

            /* ==================== SCROLLBARS ==================== */
            QScrollBar:vertical {
                background-color: #191e27;
                width: 10px;
                margin: 2px;
                border-radius: 5px;
            }

            QScrollBar::handle:vertical {
                background-color: #3a4655;
                min-height: 25px;
                border-radius: 5px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #10b981;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }

            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {
                background: none;
            }

            QScrollBar:horizontal {
                background-color: #191e27;
                height: 10px;
                margin: 2px;
                border-radius: 5px;
            }

            QScrollBar::handle:horizontal {
                background-color: #3a4655;
                min-width: 25px;
                border-radius: 5px;
            }

            QScrollBar::handle:horizontal:hover {
                background-color: #10b981;
            }

            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal {
                width: 0px;
            }

            QScrollBar::add-page:horizontal,
            QScrollBar::sub-page:horizontal {
                background: none;
            }

            /* ==================== LABELS ==================== */
            QLabel {
                background-color: transparent;
                color: #e4e8f0;
            }

            QLabel#title {
                font-size: 24px;
                font-weight: 700;
                color: #f8fafc;
            }

            QLabel#Detail_title {
                font-size: 22px;
                font-weight: 700;
                color: #10b981;
            }

            QLabel#Add_title {
                font-size: 22px;
                font-weight: 700;
                color: #10b981;
            }
            QLabel#Edit_title {
                font-size: 22px;
                font-weight: 700;
                color: #10b981;
            }
            QLabel#pay_title {
                font-size: 22px;
                font-weight: 700;
                color: #10b981;
            } 

            QLabel#muted {
                color: #8995a7;
                font-size: 13px;
            }

            /* ==================== CHECKBOXES ==================== */
            QCheckBox {
                spacing: 8px;
                color: #cbd5e1;
                background-color: transparent;
            }

            QCheckBox::indicator {
                width: 17px;
                height: 17px;
                border: 1px solid #465365;
                border-radius: 4px;
                background-color: #1c222c;
            }

            QCheckBox::indicator:checked {
                background-color: #059669;
                border-color: #10b981;
            }

            QCheckBox::indicator:hover {
                border-color: #10b981;
            }

            /* ==================== COMBO BOX ==================== */
            QComboBox {
                background-color: #1c222c;
                color: #e4e8f0;
                border: 1px solid #303947;
                border-radius: 8px;
                padding: 8px 36px 8px 12px;
                min-height: 20px;
            }

            QComboBox:hover {
                border: 1px solid #465568;
            }

            QComboBox:focus {
                border: 1px solid #10b981;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border: none;
                border-left: 1px solid #3a3d4a;
                border-top-right-radius: 7px;
                border-bottom-right-radius: 7px;
                background-color: #252c38;
            }
            QComboBox::down-arrow {
                width: 10px;
                height: 10px;
            }


            QComboBox QAbstractItemView {
                background-color: #202631;
                color: #e4e8f0;
                border: 1px solid #374151;
                selection-background-color: #175c4a;
                outline: none;
            }

            /* ==================== TOOLTIP ==================== */
            QToolTip {
                background-color: #26303d;
                color: #f1f5f9;
                border: 1px solid #465365;
                border-radius: 5px;
                padding: 5px 8px;
            }
            """
        self.STYLE_ARC = """
            /* ==================== GLOBAL ==================== */
            QWidget {
                background-color: #f4f6fa;
                color: #202b3c;
                font-family: "Segoe UI", "Inter", sans-serif;
                font-size: 14px;
            }

            /* ==================== INPUTS ==================== */
            QLineEdit {
                background-color: #ffffff;
                color: #172033;
                border: 1px solid #d5dce7;
                border-radius: 8px;
                padding: 10px 12px;
                selection-background-color: #c8d9ff;
                selection-color: #172033;
            }

            QLineEdit:hover {
                border-color: #a9b8cc;
            }

            QLineEdit:focus {
                border: 1px solid #4776e6;
                background-color: #ffffff;
            }

            /* ==================== BUTTONS ==================== */
            QPushButton {
                background-color: #3569df;
                color: #ffffff;
                border: 1px solid #3569df;
                border-radius: 8px;
                padding: 9px 18px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #477bed;
                border-color: #477bed;
            }

            QPushButton:pressed {
                background-color: #2854bb;
            }

            QPushButton:disabled {
                background-color: #dce2ec;
                color: #929cad;
                border-color: #dce2ec;
            }

            QPushButton#secondary {
                background-color: #ffffff;
                color: #34445c;
                border: 1px solid #d1d9e6;
            }

            QPushButton#secondary:hover {
                background-color: #edf2f9;
                border-color: #a9b8cc;
            }

            QPushButton#danger {
                background-color: #c73745;
                color: #ffffff;
                border: 1px solid #c73745;
            }

            QPushButton#danger:hover {
                background-color: #e04b58;
            }

            /* ==================== TABLE ==================== */
            QTableWidget {
                background-color: #ffffff;
                alternate-background-color: #f6f8fc;
                color: #263348;
                border: 1px solid #dce2ec;
                border-radius: 10px;
                gridline-color: #edf0f5;
                selection-background-color: #dce7ff;
                selection-color: #183b83;
                outline: none;
            }

            QTableWidget::item {
                padding: 7px;
                border: none;
            }

            QTableWidget::item:hover {
                background-color: #edf3ff;
            }

            QTableWidget::item:selected {
                background-color: #d5e2ff;
                color: #183b83;
            }

            QHeaderView {
                background-color: #f4f6fa;
            }

            QHeaderView::section {
                background-color: #edf1f7;
                color: #53647d;
                border: none;
                border-bottom: 1px solid #d7dfeb;
                padding: 11px 8px;
                font-weight: 600;
            }

            QTableCornerButton::section {
                background-color: #edf1f7;
                border: none;
            }

            /* ==================== SCROLLBARS ==================== */
            QScrollBar:vertical {
                background: #f4f6fa;
                width: 10px;
                margin: 2px;
            }

            QScrollBar::handle:vertical {
                background: #c1ccdc;
                min-height: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background: #4776e6;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }

            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {
                background: transparent;
            }

            QScrollBar:horizontal {
                background: #f4f6fa;
                height: 10px;
                margin: 2px;
            }

            QScrollBar::handle:horizontal {
                background: #c1ccdc;
                min-width: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:horizontal:hover {
                background: #4776e6;
            }

            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal {
                width: 0px;
            }

            QScrollBar::add-page:horizontal,
            QScrollBar::sub-page:horizontal {
                background: transparent;
            }

            /* ==================== LABELS ==================== */
            QLabel {
                background: transparent;
                color: #202b3c;
            }

            QLabel#title {
                font-size: 25px;
                font-weight: 700;
                color: #172033;
            }

            QLabel#Detail_title,
            QLabel#Add_title,
            QLabel#Edit_title {
                font-size: 22px;
                font-weight: 700;
                color: #3569df;
            }

            QLabel#muted {
                color: #738198;
                font-size: 13px;
            }

            /* ==================== CHECKBOXES ==================== */
            QCheckBox {
                spacing: 8px;
                color: #34445c;
                background: transparent;
            }

            QCheckBox::indicator {
                width: 17px;
                height: 17px;
                border: 1px solid #bac6d8;
                border-radius: 4px;
                background: #ffffff;
            }

            QCheckBox::indicator:checked {
                background: #3569df;
                border-color: #3569df;
            }

            QCheckBox::indicator:hover {
                border-color: #4776e6;
            }

            /* ==================== COMBO BOX ==================== */
            QComboBox {
                background: #ffffff;
                color: #202b3c;
                border: 1px solid #d5dce7;
                border-radius: 8px;
                padding: 8px 36px 8px 12px;
                min-height: 20px;
            }

            QComboBox:hover {
                border-color: #a9b8cc;
            }

            QComboBox:focus {
                border-color: #4776e6;
            }

            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border: none;
                border-left: 1px solid #e0e5ed;
                background: #f0f3f8;
                border-top-right-radius: 7px;
                border-bottom-right-radius: 7px;
            }

            QComboBox::down-arrow {
                width: 10px;
                height: 10px;
            }

            QComboBox QAbstractItemView {
                background: #ffffff;
                color: #202b3c;
                border: 1px solid #d5dce7;
                selection-background-color: #dce7ff;
                selection-color: #183b83;
                outline: none;
            }

            /* ==================== TOOLTIP ==================== */
            QToolTip {
                background: #ffffff;
                color: #202b3c;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 5px 8px;
            }
            """
        self.STYLE_OBS = """
            /* ==================== GLOBAL ==================== */
            QWidget {
                background-color: #15141c;
                color: #eeeaf7;
                font-family: "Segoe UI", "Inter", sans-serif;
                font-size: 14px;
            }

            /* ==================== INPUTS ==================== */
            QLineEdit {
                background-color: #201e2a;
                color: #f7f4ff;
                border: 1px solid #393347;
                border-radius: 8px;
                padding: 10px 12px;
                selection-background-color: #7046c7;
            }

            QLineEdit:hover {
                border-color: #5a4b75;
            }

            QLineEdit:focus {
                border: 1px solid #a78bfa;
                background-color: #262232;
            }

            /* ==================== BUTTONS ==================== */
            QPushButton {
                background-color: #7046c7;
                color: #ffffff;
                border: 1px solid #7046c7;
                border-radius: 8px;
                padding: 9px 18px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #855be0;
                border-color: #855be0;
            }

            QPushButton:pressed {
                background-color: #5b35a8;
            }

            QPushButton:disabled {
                background-color: #30283d;
                color: #8d829f;
                border-color: #30283d;
            }

            QPushButton#secondary {
                background-color: #252230;
                color: #ddd5ed;
                border: 1px solid #423a53;
            }

            QPushButton#secondary:hover {
                background-color: #332d42;
                border-color: #65547f;
            }

            QPushButton#danger {
                background-color: #a32d4b;
                color: #ffffff;
                border: 1px solid #a32d4b;
            }

            QPushButton#danger:hover {
                background-color: #d13f61;
            }

            /* ==================== TABLE ==================== */
            QTableWidget {
                background-color: #1a1822;
                alternate-background-color: #211e2b;
                color: #e3ddef;
                border: 1px solid #373043;
                border-radius: 10px;
                gridline-color: #2d2739;
                selection-background-color: #49336d;
                selection-color: #ffffff;
                outline: none;
            }

            QTableWidget::item {
                padding: 7px;
                border: none;
            }

            QTableWidget::item:hover {
                background-color: #30263e;
            }

            QTableWidget::item:selected {
                background-color: #51397d;
                color: #ffffff;
            }

            QHeaderView {
                background-color: #15141c;
            }

            QHeaderView::section {
                background-color: #252230;
                color: #b9accf;
                border: none;
                border-bottom: 1px solid #443851;
                padding: 11px 8px;
                font-weight: 600;
            }

            QTableCornerButton::section {
                background-color: #252230;
                border: none;
            }

            /* ==================== SCROLLBARS ==================== */
            QScrollBar:vertical {
                background: #1a1822;
                width: 10px;
                margin: 2px;
            }

            QScrollBar::handle:vertical {
                background: #504362;
                min-height: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background: #a78bfa;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }

            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {
                background: transparent;
            }

            QScrollBar:horizontal {
                background: #1a1822;
                height: 10px;
                margin: 2px;
            }

            QScrollBar::handle:horizontal {
                background: #504362;
                min-width: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:horizontal:hover {
                background: #a78bfa;
            }

            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal {
                width: 0px;
            }

            QScrollBar::add-page:horizontal,
            QScrollBar::sub-page:horizontal {
                background: transparent;
            }

            /* ==================== LABELS ==================== */
            QLabel {
                background: transparent;
                color: #eeeaf7;
            }

            QLabel#title {
                font-size: 25px;
                font-weight: 700;
                color: #faf7ff;
            }

            QLabel#Detail_title,
            QLabel#Add_title,
            QLabel#Edit_title {
                font-size: 22px;
                font-weight: 700;
                color: #c4a7ff;
            }

            QLabel#muted {
                color: #a198b2;
                font-size: 13px;
            }

            /* ==================== CHECKBOXES ==================== */
            QCheckBox {
                spacing: 8px;
                color: #ddd5ed;
                background: transparent;
            }

            QCheckBox::indicator {
                width: 17px;
                height: 17px;
                border: 1px solid #5a4d70;
                border-radius: 4px;
                background: #201e2a;
            }

            QCheckBox::indicator:checked {
                background: #7046c7;
                border-color: #a78bfa;
            }

            QCheckBox::indicator:hover {
                border-color: #a78bfa;
            }

            /* ==================== COMBO BOX ==================== */
            QComboBox {
                background: #201e2a;
                color: #eeeaf7;
                border: 1px solid #393347;
                border-radius: 8px;
                padding: 8px 36px 8px 12px;
                min-height: 20px;
            }

            QComboBox:hover {
                border-color: #5a4b75;
            }

            QComboBox:focus {
                border-color: #a78bfa;
            }

            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border: none;
                border-left: 1px solid #423a53;
                background: #2b2637;
                border-top-right-radius: 7px;
                border-bottom-right-radius: 7px;
            }

            QComboBox::down-arrow {
                width: 10px;
                height: 10px;
            }

            QComboBox QAbstractItemView {
                background: #252230;
                color: #eeeaf7;
                border: 1px solid #423a53;
                selection-background-color: #51397d;
                selection-color: #ffffff;
                outline: none;
            }

            /* ==================== TOOLTIP ==================== */
            QToolTip {
                background: #2b2637;
                color: #faf7ff;
                border: 1px solid #5a4d70;
                border-radius: 5px;
                padding: 5px 8px;
            }
            """

        self.STYLE_BLUE = """
            /* ==================== GLOBAL ==================== */
            QWidget {
                background-color: #101522;
                color: #e7ecf5;
                font-family: "Segoe UI", "Inter", sans-serif;
                font-size: 14px;
            }

            /* ==================== INPUTS ==================== */
            QLineEdit {
                background-color: #191f30;
                color: #f1f5ff;
                border: 1px solid #303b54;
                border-radius: 8px;
                padding: 10px 12px;
                selection-background-color: #315ee8;
            }

            QLineEdit:hover {
                border-color: #526486;
            }

            QLineEdit:focus {
                border: 1px solid #6388ff;
                background-color: #1c2539;
            }

            /* ==================== BUTTONS ==================== */
            QPushButton {
                background-color: #4169f5;
                color: #ffffff;
                border: 1px solid #4169f5;
                border-radius: 8px;
                padding: 9px 18px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #5c80ff;
                border-color: #5c80ff;
            }

            QPushButton:pressed {
                background-color: #3154d4;
            }

            QPushButton:disabled {
                background-color: #293149;
                color: #7f8ba6;
                border-color: #293149;
            }

            QPushButton#secondary {
                background-color: #20283a;
                color: #cbd5e8;
                border: 1px solid #38445d;
            }

            QPushButton#secondary:hover {
                background-color: #2b3650;
                border-color: #506385;
            }

            QPushButton#danger {
                background-color: #a92940;
                color: #ffffff;
                border: 1px solid #a92940;
            }

            QPushButton#danger:hover {
                background-color: #d83d55;
            }

            /* ==================== TABLE ==================== */
            QTableWidget {
                background-color: #151b2a;
                alternate-background-color: #192133;
                color: #dce4f3;
                border: 1px solid #2d3850;
                border-radius: 10px;
                gridline-color: #242e43;
                selection-background-color: #263f78;
                selection-color: #ffffff;
                outline: none;
            }

            QTableWidget::item {
                padding: 7px;
                border: none;
            }

            QTableWidget::item:hover {
                background-color: #222f49;
            }

            QTableWidget::item:selected {
                background-color: #2b4d91;
                color: #ffffff;
            }

            QHeaderView {
                background-color: #101522;
            }

            QHeaderView::section {
                background-color: #20283a;
                color: #aab8d3;
                border: none;
                border-bottom: 1px solid #37445c;
                padding: 11px 8px;
                font-weight: 600;
            }

            QTableCornerButton::section {
                background-color: #20283a;
                border: none;
            }

            /* ==================== SCROLLBARS ==================== */
            QScrollBar:vertical {
                background: #151b2a;
                width: 10px;
                margin: 2px;
            }

            QScrollBar::handle:vertical {
                background: #3b4967;
                min-height: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background: #6388ff;
            }

            QScrollBar::add-line:vertical,
            QScrollBar::sub-line:vertical {
                height: 0px;
            }

            QScrollBar::add-page:vertical,
            QScrollBar::sub-page:vertical {
                background: transparent;
            }

            QScrollBar:horizontal {
                background: #151b2a;
                height: 10px;
                margin: 2px;
            }

            QScrollBar::handle:horizontal {
                background: #3b4967;
                min-width: 25px;
                border-radius: 4px;
            }

            QScrollBar::handle:horizontal:hover {
                background: #6388ff;
            }

            QScrollBar::add-line:horizontal,
            QScrollBar::sub-line:horizontal {
                width: 0px;
            }

            QScrollBar::add-page:horizontal,
            QScrollBar::sub-page:horizontal {
                background: transparent;
            }

            /* ==================== LABELS ==================== */
            QLabel {
                background: transparent;
                color: #e7ecf5;
            }

            QLabel#title {
                font-size: 25px;
                font-weight: 700;
                color: #f5f7ff;
            }

            QLabel#Detail_title,
            QLabel#Add_title,
            QLabel#Edit_title,
            QLabel#pay_title,
            {
                font-size: 22px;
                font-weight: 700;
                color: #7c9bff;
            }


            QLabel#muted {
                color: #8d9bb7;
                font-size: 13px;
            }

            /* ==================== CHECKBOXES ==================== */
            QCheckBox {
                spacing: 8px;
                color: #cbd5e8;
                background: transparent;
            }

            QCheckBox::indicator {
                width: 17px;
                height: 17px;
                border: 1px solid #455573;
                border-radius: 4px;
                background: #191f30;
            }

            QCheckBox::indicator:checked {
                background: #4169f5;
                border-color: #7c9bff;
            }

            QCheckBox::indicator:hover {
                border-color: #7c9bff;
            }

            /* ==================== COMBO BOX ==================== */
            QComboBox {
                background: #191f30;
                color: #e7ecf5;
                border: 1px solid #303b54;
                border-radius: 8px;
                padding: 8px 36px 8px 12px;
                min-height: 20px;
            }

            QComboBox:hover {
                border-color: #526486;
            }

            QComboBox:focus {
                border-color: #6388ff;
            }

            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 30px;
                border: none;
                border-left: 1px solid #38445d;
                background: #252e42;
                border-top-right-radius: 7px;
                border-bottom-right-radius: 7px;
            }

            QComboBox::down-arrow {
                width: 10px;
                height: 10px;
            }

            QComboBox QAbstractItemView {
                background: #20283a;
                color: #e7ecf5;
                border: 1px solid #38445d;
                selection-background-color: #2b4d91;
                selection-color: #ffffff;
                outline: none;
            }

            /* ==================== TOOLTIP ==================== */
            QToolTip {
                background: #252e42;
                color: #f1f5ff;
                border: 1px solid #455573;
                border-radius: 5px;
                padding: 5px 8px;
            }
            """
        self.STYLE_GREEN =  """
        /* ==================== GLOBAL ==================== */
        QWidget {
            background-color: #111714;
            color: #e5eee8;
            font-family: "Segoe UI", "Inter", sans-serif;
            font-size: 14px;
        }

        /* ==================== INPUTS ==================== */
        QLineEdit {
            background-color: #19221d;
            color: #f0fdf4;
            border: 1px solid #2d4034;
            border-radius: 8px;
            padding: 10px 12px;
            selection-background-color: #047857;
        }

        QLineEdit:hover {
            border-color: #42634d;
        }

        QLineEdit:focus {
            border: 1px solid #34d399;
            background-color: #1c2921;
        }

        /* ==================== BUTTONS ==================== */
        QPushButton {
            background-color: #059669;
            color: #ffffff;
            border: 1px solid #059669;
            border-radius: 8px;
            padding: 9px 18px;
            font-weight: 600;
        }

        QPushButton:hover {
            background-color: #10b981;
            border-color: #10b981;
        }

        QPushButton:pressed {
            background-color: #047857;
        }

        QPushButton:disabled {
            background-color: #26332b;
            color: #78877c;
            border-color: #26332b;
        }

        QPushButton#secondary {
            background-color: #202b24;
            color: #d1e0d5;
            border: 1px solid #35483a;
        }

        QPushButton#secondary:hover {
            background-color: #2b3a30;
            border-color: #4c6653;
        }

        QPushButton#danger {
            background-color: #991b1b;
            color: #ffffff;
            border: 1px solid #991b1b;
        }

        QPushButton#danger:hover {
            background-color: #dc2626;
        }

        /* ==================== TABLE ==================== */
        QTableWidget {
            background-color: #151d18;
            alternate-background-color: #19241d;
            color: #dce8df;
            border: 1px solid #2c3b30;
            border-radius: 10px;
            gridline-color: #25352a;
            selection-background-color: #155e43;
            selection-color: #ffffff;
            outline: none;
        }

        QTableWidget::item {
            padding: 7px;
            border: none;
        }

        QTableWidget::item:hover {
            background-color: #24392b;
        }

        QTableWidget::item:selected {
            background-color: #166044;
            color: #ffffff;
        }

        QHeaderView {
            background-color: #111714;
        }

        QHeaderView::section {
            background-color: #202b24;
            color: #a7c0ae;
            border: none;
            border-bottom: 1px solid #35483a;
            padding: 11px 8px;
            font-weight: 600;
        }

        QTableCornerButton::section {
            background-color: #202b24;
            border: none;
        }

        /* ==================== SCROLLBARS ==================== */
        QScrollBar:vertical {
            background: #151d18;
            width: 10px;
            margin: 2px;
        }

        QScrollBar::handle:vertical {
            background: #405748;
            min-height: 25px;
            border-radius: 4px;
        }

        QScrollBar::handle:vertical:hover {
            background: #34d399;
        }

        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {
            height: 0px;
        }

        QScrollBar::add-page:vertical,
        QScrollBar::sub-page:vertical {
            background: transparent;
        }

        QScrollBar:horizontal {
            background: #151d18;
            height: 10px;
            margin: 2px;
        }

        QScrollBar::handle:horizontal {
            background: #405748;
            min-width: 25px;
            border-radius: 4px;
        }

        QScrollBar::handle:horizontal:hover {
            background: #34d399;
        }

        QScrollBar::add-line:horizontal,
        QScrollBar::sub-line:horizontal {
            width: 0px;
        }

        QScrollBar::add-page:horizontal,
        QScrollBar::sub-page:horizontal {
            background: transparent;
        }

        /* ==================== LABELS ==================== */
        QLabel {
            background: transparent;
            color: #e5eee8;
        }

        QLabel#title {
            font-size: 25px;
            font-weight: 700;
            color: #f0fdf4;
        }

        QLabel#Detail_title,
        QLabel#Add_title,
        QLabel#Edit_title {
            font-size: 22px;
            font-weight: 700;
            color: #34d399;
        }

        QLabel#muted {
            color: #8da596;
            font-size: 13px;
        }

        /* ==================== CHECKBOXES ==================== */
        QCheckBox {
            spacing: 8px;
            color: #d1e0d5;
            background: transparent;
        }

        QCheckBox::indicator {
            width: 17px;
            height: 17px;
            border: 1px solid #42604b;
            border-radius: 4px;
            background: #19221d;
        }

        QCheckBox::indicator:checked {
            background: #059669;
            border-color: #34d399;
        }

        QCheckBox::indicator:hover {
            border-color: #34d399;
        }

        /* ==================== COMBO BOX ==================== */
        QComboBox {
            background: #19221d;
            color: #e5eee8;
            border: 1px solid #2d4034;
            border-radius: 8px;
            padding: 8px 36px 8px 12px;
            min-height: 20px;
        }

        QComboBox:hover {
            border-color: #42634d;
        }

        QComboBox:focus {
            border-color: #34d399;
        }

        QComboBox::drop-down {
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 30px;
            border: none;
            border-left: 1px solid #35483a;
            background: #243129;
            border-top-right-radius: 7px;
            border-bottom-right-radius: 7px;
        }

        QComboBox::down-arrow {
            width: 10px;
            height: 10px;
        }

        QComboBox QAbstractItemView {
            background: #202b24;
            color: #e5eee8;
            border: 1px solid #35483a;
            selection-background-color: #166044;
            selection-color: #ffffff;
            outline: none;
        }

        /* ==================== TOOLTIP ==================== */
        QToolTip {
            background: #243129;
            color: #f0fdf4;
            border: 1px solid #42604b;
            border-radius: 5px;
            padding: 5px 8px;
        }
        """
        self.STYLE_GENT = """
        /* ==================== GLOBAL ==================== */
        QWidget {
            background-color: #181a1f;
            color: #e0e2e7;
            font-family: "Segoe UI", "Inter", sans-serif;
            font-size: 14px;
        }

        /* ==================== INPUT FIELDS ==================== */
        QLineEdit {
            background-color: #202329;
            color: #e8eaf0;
            border: 1px solid #353941;
            border-radius: 7px;
            padding: 9px 11px;
            selection-background-color: #405a83;
            selection-color: #ffffff;
        }

        QLineEdit:hover {
            border-color: #4a505b;
        }

        QLineEdit:focus {
            border: 1px solid #7189ad;
            background-color: #23262d;
        }

        /* ==================== BUTTONS ==================== */
        QPushButton {
            background-color: #435a7b;
            color: #ffffff;
            border: 1px solid #435a7b;
            border-radius: 7px;
            padding: 9px 17px;
            font-weight: 500;
        }

        QPushButton:hover {
            background-color: #506a90;
            border-color: #506a90;
        }

        QPushButton:pressed {
            background-color: #364963;
        }

        QPushButton:disabled {
            background-color: #292c32;
            color: #727680;
            border-color: #292c32;
        }

        /* Secondary button */
        QPushButton#secondary {
            background-color: #24272d;
            color: #c8cbd2;
            border: 1px solid #3a3e46;
        }

        QPushButton#secondary:hover {
            background-color: #2d3139;
            border-color: #50555f;
        }

        /* Danger button */
        QPushButton#danger {
            background-color: #742f35;
            color: #ffffff;
            border: 1px solid #742f35;
        }

        QPushButton#danger:hover {
            background-color: #913a42;
            border-color: #913a42;
        }

        /* ==================== TABLE ==================== */
        QTableWidget {
            background-color: #1c1f25;
            alternate-background-color: #202329;
            color: #d9dce3;
            border: 1px solid #333740;
            border-radius: 8px;
            gridline-color: #2b2e35;
            selection-background-color: #34465f;
            selection-color: #ffffff;
            outline: none;
        }

        QTableWidget::item {
            padding: 7px;
            border: none;
        }

        QTableWidget::item:hover {
            background-color: #292d35;
        }

        QTableWidget::item:selected {
            background-color: #34465f;
            color: #ffffff;
        }

        QHeaderView {
            background-color: #181a1f;
        }

        QHeaderView::section {
            background-color: #25282f;
            color: #aeb4bf;
            border: none;
            border-bottom
        """
        self.Dark = """
        /* ==================== GLOBAL ==================== */
        QWidget {
            background-color: #181a1f;
            color: #e0e2e7;
            font-family: "Segoe UI", "Inter", sans-serif;
            font-size: 14px;
        }

        /* ==================== INPUT FIELDS ==================== */
        QLineEdit {
            background-color: #202329;
            color: #e8eaf0;
            border: 1px solid #353941;
            border-radius: 7px;
            padding: 9px 11px;
            selection-background-color: #405a83;
            selection-color: #ffffff;
        }

        QLineEdit:hover {
            border-color: #4a505b;
        }

        QLineEdit:focus {
            border: 1px solid #7189ad;
            background-color: #23262d;
        }

        /* ==================== BUTTONS ==================== */
        QPushButton {
            background-color: #435a7b;
            color: #ffffff;
            border: 1px solid #435a7b;
            border-radius: 7px;
            padding: 9px 17px;
            font-weight: 500;
        }

        QPushButton:hover {
            background-color: #506a90;
            border-color: #506a90;
        }

        QPushButton:pressed {
            background-color: #364963;
        }

        QPushButton:disabled {
            background-color: #292c32;
            color: #727680;
            border-color: #292c32;
        }

        /* Secondary button */
        QPushButton#secondary {
            background-color: #24272d;
            color: #c8cbd2;
            border: 1px solid #3a3e46;
        }

        QPushButton#secondary:hover {
            background-color: #2d3139;
            border-color: #50555f;
        }

        /* Danger button */
        QPushButton#danger {
            background-color: #742f35;
            color: #ffffff;
            border: 1px solid #742f35;
        }

        QPushButton#danger:hover {
            background-color: #913a42;
            border-color: #913a42;
        }

        /* ==================== TABLE ==================== */
        QTableWidget {
            background-color: #1c1f25;
            alternate-background-color: #202329;
            color: #d9dce3;
            border: 1px solid #333740;
            border-radius: 8px;
            gridline-color: #2b2e35;
            selection-background-color: #34465f;
            selection-color: #ffffff;
            outline: none;
        }

        QTableWidget::item {
            padding: 7px;
            border: none;
        }

        QTableWidget::item:hover {
            background-color: #292d35;
        }

        QTableWidget::item:selected {
            background-color: #34465f;
            color: #ffffff;
        }

        QHeaderView {
            background-color: #181a1f;
        }

        QHeaderView::section {
            background-color: #25282f;
            color: #aeb4bf;
            border: none;
            border-bottom: 1px solid #393d46;
            padding: 11px 9px;
            font-weight: 600;
        }

        QTableCornerButton::section {
            background-color: #25282f;
            border: none;
        }

        /* ==================== SCROLLBARS ==================== */
        QScrollBar:vertical {
            background-color: #1c1f25;
            width: 9px;
            margin: 2px;
            border: none;
        }

        QScrollBar::handle:vertical {
            background-color: #454a55;
            min-height: 25px;
            border-radius: 4px;
        }

        QScrollBar::handle:vertical:hover {
            background-color: #626a79;
        }

        QScrollBar::add-line:vertical,
        QScrollBar::sub-line:vertical {
            height: 0px;
            border: none;
        }

        QScrollBar::add-page:vertical,
        QScrollBar::sub-page:vertical {
            background: transparent;
        }

        QScrollBar:horizontal {
            background-color: #1c1f25;
            height: 9px;
            margin: 2px;
            border: none;
        }

        QScrollBar::handle:horizontal {
            background-color: #454a55;
            min-width: 25px;
            border-radius: 4px;
        }

        QScrollBar::handle:horizontal:hover {
            background-color: #626a79;
        }

        QScrollBar::add-line:horizontal,
        QScrollBar::sub-line:horizontal {
            width: 0px;
            border: none;
        }

        QScrollBar::add-page:horizontal,
        QScrollBar::sub-page:horizontal {
            background: transparent;
        }

        /* ==================== LABELS ==================== */
        QLabel {
            background: transparent;
            color: #e0e2e7;
        }

        QLabel#title {
            font-size: 25px;
            font-weight: 700;
            color: #f0f1f4;
        }

        QLabel#Detail_title,
        QLabel#Add_title,
        QLabel#Edit_title {
            font-size: 22px;
            font-weight: 600;
            color: #9aafce;
        }

        QLabel#muted {
            color: #9297a2;
            font-size: 13px;
        }

        /* ==================== CHECKBOXES ==================== */
        QCheckBox {
            spacing: 8px;
            color: #d0d3da;
            background: transparent;
        }

        QCheckBox::indicator {
            width: 16px;
            height: 16px;
            border: 1px solid #505560;
            border-radius: 4px;
            background-color: #202329;
        }

        QCheckBox::indicator:checked {
            background-color: #526b8e;
            border-color: #7189ad;
        }

        QCheckBox::indicator:hover {
            border-color: #8498b6;
        }

        /* ==================== COMBO BOX ==================== */
        QComboBox {
            background-color: #202329;
            color: #e0e2e7;
            border: 1px solid #353941;
            border-radius: 7px;
            padding: 8px 34px 8px 11px;
            min-height: 20px;
        }

        QComboBox:hover {
            border-color: #4a505b;
        }

        QComboBox:focus {
            border-color: #7189ad;
        }

        QComboBox::drop-down {
            subcontrol-origin: padding;
            subcontrol-position: top right;
            width: 28px;
            border: none;
            border-left: 1px solid #353941;
            background-color: #292c33;
            border-top-right-radius: 6px;
            border-bottom-right-radius: 6px;
        }

        QComboBox::down-arrow {
            width: 10px;
            height: 10px;
        }

        QComboBox QAbstractItemView {
            background-color: #25282f;
            color: #e0e2e7;
            border: 1px solid #3a3e46;
            selection-background-color: #34465f;
            selection-color: #ffffff;
            outline: none;
        }

        /* ==================== TOOLTIP ==================== */
        QToolTip {
            background-color: #292c33;
            color: #e8eaf0;
            border: 1px solid #454a55;
            border-radius: 5px;
            padding: 5px 8px;
        }
        """



    def get(self):
        return self.STYLE
    



