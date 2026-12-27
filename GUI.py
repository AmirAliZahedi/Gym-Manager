
from functions import user
from datetime import date
from STYLE import style
import sys 


from PyQt6.QtCore import Qt
from PyQt6.QtGui import QColor , QIcon
from PyQt6.QtWidgets import (
    QAbstractItemView, QApplication, QCheckBox, QDialog, QDialogButtonBox,
    QFormLayout, QHBoxLayout, QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMessageBox, QPushButton, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget, QComboBox
)



class AddUserDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)  
        self.setWindowTitle("Add member")
        self.resize(340,400)

        self.title = QLabel("Add Member")
        self.title.setObjectName("Add_title")
        
        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("Full name")
        self.number_edit = QLineEdit()
        self.number_edit.setPlaceholderText("Phone number")
        self.date_1_edit = QLineEdit()
        self.date_1_edit.setPlaceholderText("Starts")
        self.date_2_edit = QLineEdit()
        self.date_2_edit.setPlaceholderText("Expieres")
        self.paid_check = QCheckBox("Paid now (starts a 30-day subscription)")
        

       
        form = QFormLayout()
        form.addWidget(self.title)
        form.addRow("Name", self.name_edit)
        form.addRow("Number", self.number_edit)
        form.addRow("Start", self.date_1_edit)
        form.addRow("Expire",self.date_2_edit)
        form.addRow("", self.paid_check)
        "#FFFFFF"
        
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        
        root = QVBoxLayout(self)
        root.addLayout(form)      
        root.addWidget(buttons)

    
    def accept(self):
        if not self.name_edit.text().strip():
            QMessageBox.warning(self, "Missing name", "Name can't be empty.")
            return  
        super().accept()  

    def values(self):
        """Called by the main window after exec() returns Accepted."""
        return (
            self.name_edit.text().strip(),
            self.number_edit.text().strip() or None,
            self.date_1_edit.text().strip() or None,
            self.date_2_edit.text().strip() or None,
            self.paid_check.isChecked(),
        )

class Member_Edit(QDialog):
    def __init__(self,name,number,date_1,date_2,parent=None):
        super().__init__(parent,Qt.WindowType.Window)
        self.setWindowTitle("Edit Member")
        self.resize(500,300)

        self.title = QLabel("Edit Member")
        self.title.setObjectName("Edit_title")

        self.name_edit = QLineEdit()
        self.name_edit.setText(str(name))
        self.number_edit = QLineEdit()
        self.number_edit.setText(str(number))
        self.date_1_edit = QLineEdit()
        self.date_1_edit.setText(str(date_1))
        self.date_2_edit = QLineEdit()
        self.date_2_edit.setText(str(date_2))

        form = QFormLayout()
        form.addWidget(self.title)
        form.addRow("Name", self.name_edit)
        form.addRow("Number", self.number_edit)
        form.addRow("start", self.date_1_edit)
        form.addRow("expire", self.date_2_edit)

        bottons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )

        bottons.accepted.connect(self.accept)
        bottons.rejected.connect(self.reject)

        root = QVBoxLayout(self)
        root.addLayout(form)
        root.addWidget(bottons)

    def accept(self):
        if not self.name_edit.text().strip():
            QMessageBox.warning(self, "Missing name", "Name can't be empty.")
            return  # stay open
        super().accept()

    def values(self):
        return(
                self.name_edit.text().strip() or None,
                self.number_edit.text().strip() or None,
                self.date_1_edit.text().strip() or None,
                self.date_2_edit.text().strip() or None
        )

class Memeber_pay(QDialog):
    def __init__(self,name , date_1, date_2, parent=None):
        super().__init__(parent,Qt.WindowType.Window)
        self.setWindowTitle("Member Payment")
        self.resize(400,200)

        self.title = QLabel("Payment")
        self.title.setObjectName("pay_title")

        self.paid = QCheckBox("Paid now (starts a 30-day subscription)")
        self.plus_30 = QCheckBox("add one more 30 day sub")
        self.date_1_label = QLineEdit()
        self.date_1_label.setText(date_1)
        self.date_2_label = QLineEdit()
        self.date_2_label.setText(date_2)

        form =QFormLayout()
        form.addWidget(self.title)
        form.addRow("start", self.date_1_label)
        form.addRow("expire", self.date_2_label)
        form.addRow("", self.paid)
        form.addRow("", self.plus_30)

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )

        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        root = QVBoxLayout(self)
        root.addLayout(form)
        root.addWidget(buttons)
    def accept(self):
                if self.paid.isChecked() is False and self.date_1_label.text().strip() is None or self.date_2_label.text().strip()  is None :
                    QMessageBox.warning(self, "empty fields", "Please fill the start and expire fields or check the paid box.")
                    return  # stay open
                super().accept()
        
    def values(self):
        return(
            self.paid.isChecked(),
            self.date_1_label.text().strip() or None,
            self.date_2_label.text().strip() or None, 
            self.plus_30.isChecked()
            )

class Member_Details(QWidget) :
    def __init__(self,name,number,hist,parent=None):
        super().__init__(parent,Qt.WindowType.Window)
        self.columns =[ "start" , "end"]
        self.setWindowTitle("Member History")
        self.resize(500,300)

        self.title = QLabel("Memeber Details")
        self.title.setObjectName("Detail_title")

        self.name_label = QLabel(f"Name: {name}")
        self.name_label.setObjectName("detail_name")
        self.number_lable = QLabel(f"Number: {number or "None"}")

        header = QVBoxLayout()
        header.addWidget(self.title)
        header.addWidget(self.name_label)
        header.addWidget(self.number_lable)

        self.table = QTableWidget(0,len(self.columns))
        self.table.setHorizontalHeaderLabels(self.columns)
        self.table.verticalHeader().setVisible(False)


        central = QWidget()
        root= QVBoxLayout(central)
        root.setContentsMargins(20,20,20,20)
        root.addLayout(header)
        root.addWidget(self.table)
        self.setLayout(root)


        if hist is not None :
            data = hist["hist"]
            self.table.setRowCount(len(data))
            for row_index , sub in enumerate(data) : 
                d1 ,d2 = sub[0] , sub[1]
                self.table.setItem(row_index, 0,QTableWidgetItem(str(d1)))
                self.table.setItem(row_index,1,QTableWidgetItem(str(d2)))

class MainWindow(QMainWindow):
    COLUMNS = ["ID", "Name", "Number", "Start", "Expires", "Days left"]

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Membership Manager")
        self.resize(900, 600)
        self.setWindowIcon(QIcon("icon.png"))
          # one instance for the whole app's lifetime
        self.user = user()

        self._build_ui()
        self.refresh()

    def _build_ui(self):
        # --- header row ---
        title = QLabel("Members")
        title.setObjectName("title")        # lets QSS target it: QLabel#title
        self.count_label = QLabel("")
        self.count_label.setObjectName("muted")

        header = QHBoxLayout()
        header.addWidget(title)
        header.addWidget(self.count_label)
        header.addStretch()                 # flexible spacer, pushes things apart

        self.search = QLineEdit()
        self.search.setPlaceholderText("Search name or number...")
        # textChanged fires on every keystroke and passes the new text to the
        # slot. We ignore the argument and just refresh (it reads the box).
        self.search.textChanged.connect(self.refresh)

        add_btn = QPushButton("+ Add")
        pay_btn = QPushButton("Pay")
        del_btn = QPushButton("Delete")
        det_btn = QPushButton("Details")
        edt_btn  =QPushButton("Edite")
        del_btn.setObjectName("danger")
        edt_btn.setObjectName("edit")
        det_btn.setObjectName("detail")


        add_btn.clicked.connect(self.on_add)
        pay_btn.clicked.connect(self.on_pay)
        del_btn.clicked.connect(self.on_delete)
        det_btn.clicked.connect(self.on_details)
        edt_btn.clicked.connect(self.on_edit)

        toolbar = QHBoxLayout()
        toolbar.addWidget(self.search, stretch=1)  # stretch: takes spare width
        toolbar.addWidget(add_btn)
        toolbar.addWidget(pay_btn)
        toolbar.addWidget(det_btn)
        toolbar.addWidget(edt_btn)
        toolbar.addWidget(del_btn)

        self.view_selector = QComboBox()
        self.view_selector.addItems([ 
            "All members",
            "Sort by expiration",
            "Expired members",
            "Expiring within 7 days",
            ])
        view_layout = QHBoxLayout()
        view_layout.addWidget(QLabel("View: "))
        view_layout.addWidget(self.view_selector)
        view_layout.addStretch()
        self.view_selector.currentIndexChanged.connect(self.refresh)

        # --- table ---
        self.table = QTableWidget(0, len(self.COLUMNS))
        self.table.setHorizontalHeaderLabels(self.COLUMNS)
        self.table.verticalHeader().setVisible(False)             # hide row numbers
        self.table.setAlternatingRowColors(True)
        self.table.setShowGrid(False)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        # --- assemble: a QMainWindow needs ONE central widget ---
        # Pattern: make a plain QWidget, give it a layout, set it as central.
        central = QWidget()
        root = QVBoxLayout(central)
        root.setContentsMargins(20, 20, 20, 20)  # outer padding
        root.setSpacing(14)                      # gap between children
        root.addLayout(header)
        root.addLayout(toolbar)
        root.addLayout(view_layout)
        root.addWidget(self.table)
        self.setCentralWidget(central)

        self.statusBar().showMessage("Ready")


    def refresh_(self):
        """Reload from DB and redraw the table. Call after ANY change.
        Simple and reliable approach: always redraw everything from the DB
        (fine for thousands of rows)."""
        rows = self.user.users_list_show()

        q = self.search.text().strip().lower()
        if q:
            rows = [r for r in rows
                    if q in (r[1] or "").lower() or q in (r[2] or "").lower()]

        self.table.setRowCount(len(rows))
        today = date.today()

        for row_idx, (uid, name, number, d1, d2) in enumerate(rows):
            # days left: None if never paid
            days = None if not d2 else (date.fromisoformat(d2) - today).days

            cells = [uid, name, number or "", d1 or "", d2 or "",
                     "-" if days is None else days]

            for col_idx, value in enumerate(cells):
                item = QTableWidgetItem(str(value))
                # color the "Days left" column by urgency
                if col_idx == 5 and days is not None:
                    if days < 0:
                        item.setForeground(QColor("#ff6b6b"))
                    elif days <= 7:
                        item.setForeground(QColor("#ffb347"))   
                    else:
                        item.setForeground(QColor("#5fd38d"))   
                self.table.setItem(row_idx, col_idx, item)

        self.count_label.setText(f"{len(rows)} shown")


    def refresh(self):
        """Reload members, apply search and view filters, and update the table."""

        # 1. Retrieve members from the database.
        rows = self.user.users_list_show()

        today = date.today()

        # 2. Apply search.
        q = self.search.text().strip().lower()

        if q:
            rows = [
                r for r in rows
                if q in (r[1] or "").lower()
                or q in (r[2] or "").lower()
            ]

        view = self.view_selector.currentText()

        if view == "Sort by expiration":
           
            rows.sort(
                key=lambda r: (
                    r[4] is None,
                    r[4] or "9999-12-31"
                )
            )

        elif view == "Expired members":
            rows = [
                r for r in rows
                if r[4] and date.fromisoformat(r[4]) < today
            ]

        elif view == "Expiring within 7 days":
            rows = [
                r for r in rows
                if r[4]
                and 0 <= (date.fromisoformat(r[4]) - today).days <= 7
            ]



        self.table.setRowCount(len(rows))

        for row_idx, (uid, name, number, d1, d2) in enumerate(rows):

            days = None if not d2 else (
                date.fromisoformat(d2) - today
            ).days

            cells = [
                uid,
                name,
                number or "",
                d1 or "",
                d2 or "",
                "-" if days is None else days
            ]

            for col_idx, value in enumerate(cells):

                item = QTableWidgetItem(str(value))


                if col_idx == 5 and days is not None:

                    if days < 0:
                        item.setForeground(QColor("#ff6b6b"))

                    elif days <= 7:
                        item.setForeground(QColor("#ffb347"))

                    else:
                        item.setForeground(QColor("#5fd38d"))

                self.table.setItem(row_idx, col_idx, item)

        self.count_label.setText(f"{len(rows)} shown")


    def selected_id(self):
        """Return the ID of the highlighted row, or None."""
        row = self.table.currentRow()
        if row < 0:
            return None
        return int(self.table.item(row, 0).text())

    def on_add(self):
        dialog = AddUserDialog(self)
        # exec() opens the dialog MODALLY (blocks the main window) and
        # returns when it closes. Accepted = user pressed OK.
        if dialog.exec() == QDialog.DialogCode.Accepted:
            name, number,date_1,date_2,paid = dialog.values()
            if paid is True or date_1 is None or date_2 is None :
                self.user.add_user(name=name,number=number,pay=paid)
                self.refresh()
                self.statusBar().showMessage(f"Added {name}", 3000)  # 3 s
            elif paid is False and date_2 is not None and date_2 is not None:
                self.user.add_user(name=name,number=number,date=(date_1,date_2))
                self.refresh()
                self.statusBar().showMessage(f"Added {name}", 3000)  





    def on_pay(self):
        uid = self.selected_id()
        if uid is None:
            self.statusBar().showMessage("Select a member first", 3000)
            return
        name  =  self.user.search_user(id=uid,column="name")
        date_1 = self.user.search_user(id=uid,column="date_1")
        date_2 = self.user.search_user(id=uid,column="date_2")

        dialog = Memeber_pay(name,date_1,date_2,self)
        if dialog.exec() == QDialog.DialogCode.Accepted :
            paid , date_1_ , date_2_, plus_30 = dialog.values()
            if plus_30 is  True and paid is True :
                QMessageBox.warning(self,"you can select only on check box")
                return
            else:


                
                if paid and plus_30:
                    QMessageBox.warning(
                        self,
                        "Invalid operation",
                        "You can select only one payment option."
                    )
                    return

                elif paid:
                    self.user.pay(id=uid, start_from_now=True)

                elif plus_30:
                    self.user.pay(id=uid, add_30_days=True)

                elif date_1_ and date_2_:
                    self.user.upd_user(
                        id=uid,
                        date=(date_1_, date_2_)
                    )

                else:
                    QMessageBox.warning(
                        self,
                        "Empty fields",
                        "Please fill the dates or select a payment option."
                    )
                    return

                self.refresh()
                self.statusBar().showMessage("Payment recorded", 3000)


    def on_delete(self):
        uid = self.selected_id()
        if uid is None:
            self.statusBar().showMessage("Select a member first", 3000)
            return

        answer = QMessageBox.question(
            self, "Delete member", f"Delete member #{uid}? This can't be undone."
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.user.del_user(uid)
            self.refresh()


    def on_details(self):
        uid = self.selected_id()
        if uid is None :
            self.statusBar().showMessage("select a member")
            return
        name= self.user.search_user(id=uid, column="name")
        number = self.user.search_user(id=uid, column="number")
        hist = self.user.search_user(id=uid,column="hist")
        self.hist_window = Member_Details(name,number,hist,self)
        self.hist_window.show()

    def on_edit(self):
        uid = self.selected_id()
        if uid is None : 
            self.statusBar().showMessage("select member")
            return
        name = self.user.search_user(id=uid,column="name")
        number = self.user.search_user(id=uid,column="number")
        date_1 = self.user.search_user(id=uid,column="date_1")
        date_2 = self.user.search_user(id=uid,column="date_2")

        dialog = Member_Edit(name,number,date_1,date_2,self)
        if dialog.exec() == QDialog.DialogCode.Accepted :
            name_new , number_new , date_1_new , date_2_new = dialog.values()
            if name_new is not None :
                self.user.upd_user(id=uid,name=name_new)
            if number_new is not None :
                self.user.upd_user(id=uid,number=number_new)
            if date_1_new is not None : 
                self.user.upd_user(id=uid,date=(date_1_new,None))
            if date_2_new is not None :
                self.user.upd_user(id=uid,date=(None,date_2_new))
            self.refresh()
            self.statusBar().showMessage("Member edited")

call = style()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(call.get())     
    window = MainWindow()
    window.show()                 
    sys.exit(app.exec())