import wx
import csv
import os
from datetime import datetime

# =====================================
# CONFIG
# =====================================

DEPARTMENTS = {
    "General": "GEN",
    "Cardiology": "CAR",
    "ENT": "ENT",
    "Pediatrics": "PED",
    "Dermatology": "DER"
}

token_counters = {code: 0 for code in DEPARTMENTS.values()}

OUTPUT_FILE = "appointment_tokens.csv"


# =====================================
# CSV INIT
# =====================================

def init_csv_file():
    if not os.path.exists(OUTPUT_FILE):
        with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Token", "Patient Name", "Department",
                             "Dept Code", "Date", "Time"])


# =====================================
# MAIN APP FRAME
# =====================================

class TokenApp(wx.Frame):

    def __init__(self):
        super().__init__(None, title="Hospital Appointment Token Generator",
                         size=(480, 600))

        panel = wx.Panel(self)
        vbox = wx.BoxSizer(wx.VERTICAL)

        # --------------------------------------
        # Patient name
        # --------------------------------------
        hbox1 = wx.BoxSizer(wx.HORIZONTAL)
        lbl_name = wx.StaticText(panel, label="Patient Name:")
        hbox1.Add(lbl_name, flag=wx.RIGHT, border=8)

        self.txt_name = wx.TextCtrl(panel)
        hbox1.Add(self.txt_name, proportion=1)
        vbox.Add(hbox1, flag=wx.EXPAND | wx.ALL, border=10)

        # --------------------------------------
        # Department dropdown
        # --------------------------------------
        hbox2 = wx.BoxSizer(wx.HORIZONTAL)
        lbl_dept = wx.StaticText(panel, label="Department:")
        hbox2.Add(lbl_dept, flag=wx.RIGHT, border=8)

        self.cmb_dept = wx.ComboBox(
            panel, choices=list(DEPARTMENTS.keys()),
            style=wx.CB_READONLY
        )
        self.cmb_dept.SetSelection(0)
        hbox2.Add(self.cmb_dept, proportion=1)
        vbox.Add(hbox2, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.BOTTOM, border=10)

        # --------------------------------------
        # Generate Button
        # --------------------------------------
        self.btn_generate = wx.Button(panel, label="Generate Token")
        self.btn_generate.Bind(wx.EVT_BUTTON, self.generate_token)
        vbox.Add(self.btn_generate, flag=wx.ALIGN_CENTER | wx.ALL, border=10)

        # --------------------------------------
        # Big Token Display
        # --------------------------------------
        lbl_bigtitle = wx.StaticText(panel, label="Current Token:")
        lbl_bigtitle.SetFont(wx.Font(12, wx.FONTFAMILY_DEFAULT,
                                     wx.FONTSTYLE_NORMAL,
                                     wx.FONTWEIGHT_BOLD))
        vbox.Add(lbl_bigtitle, flag=wx.ALIGN_CENTER | wx.TOP, border=10)

        self.lbl_big = wx.StaticText(panel, label="---")
        self.lbl_big.SetFont(wx.Font(28, wx.FONTFAMILY_DEFAULT,
                                     wx.FONTSTYLE_NORMAL,
                                     wx.FONTWEIGHT_BOLD))
        vbox.Add(self.lbl_big, flag=wx.ALIGN_CENTER | wx.TOP | wx.BOTTOM, border=10)

        # --------------------------------------
        # Receipt preview
        # --------------------------------------
        lbl_rect = wx.StaticText(panel, label="Receipt Preview:")
        vbox.Add(lbl_rect, flag=wx.LEFT | wx.TOP, border=10)

        self.txt_receipt = wx.TextCtrl(
            panel, style=wx.TE_MULTILINE | wx.TE_READONLY
        )
        vbox.Add(self.txt_receipt, proportion=1,
                 flag=wx.EXPAND | wx.ALL, border=10)

        panel.SetSizer(vbox)
        self.Centre()
        self.Show()

    # =====================================
    # TOKEN GENERATION LOGIC
    # =====================================

    def generate_token(self, event):

        name = self.txt_name.GetValue().strip()
        dept_name = self.cmb_dept.GetValue().strip()

        if not name:
            wx.MessageBox("Please enter patient name.", "Missing Data",
                          wx.ICON_WARNING)
            return

        if dept_name not in DEPARTMENTS:
            wx.MessageBox("Please select a department.", "Missing Data",
                          wx.ICON_WARNING)
            return

        dept_code = DEPARTMENTS[dept_name]

        # Update department counter
        token_counters[dept_code] += 1
        number = token_counters[dept_code]

        # Format CODE-001
        token_id = f"{dept_code}-{number:03d}"

        now = datetime.now()
        date_str = now.strftime("%Y-%m-%d")
        time_str = now.strftime("%H:%M:%S")

        # Save to CSV
        with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([token_id, name, dept_name,
                             dept_code, date_str, time_str])

        # Build receipt text
        receipt = (
            "============================\n"
            "   HOSPITAL APPOINTMENT\n"
            "============================\n"
            f"Token ID   : {token_id}\n"
            f"Name       : {name}\n"
            f"Department : {dept_name} ({dept_code})\n"
            f"Date       : {date_str}\n"
            f"Time       : {time_str}\n"
            "============================\n"
            "   Please wait for your turn\n"
            "============================"
        )

        # Display UI updates
        self.lbl_big.SetLabel(token_id)
        self.txt_receipt.SetValue(receipt)

        # Clear name
        self.txt_name.SetValue("")


# =====================================
# RUN THE APP
# =====================================

if __name__ == "__main__":
    init_csv_file()
    app = wx.App()
    TokenApp()
    app.MainLoop()
