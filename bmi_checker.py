import wx  

class BMI_Frame(wx.Frame):
    def __init__(self):
        super().__init__(parent=None, title='BMI Calculator', size=(400, 500))
        
        self.panel = wx.Panel(self)
        main_sizer = wx.BoxSizer(wx.VERTICAL)
        
        # 1. Title
        title_font = wx.Font(18, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        self.lbl_title = wx.StaticText(self.panel, label="BMI Calculator")
        self.lbl_title.SetFont(title_font)
        main_sizer.Add(self.lbl_title, 0, wx.ALL | wx.CENTER, 20)
        
        # 2. Weight Section
        self.lbl_weight = wx.StaticText(self.panel, label="Enter Weight (kg):")
        main_sizer.Add(self.lbl_weight, 0, wx.LEFT | wx.TOP, 15)
        
        self.txt_weight = wx.TextCtrl(self.panel)
        main_sizer.Add(self.txt_weight, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 15)

        # 3. Height Section
        self.lbl_height = wx.StaticText(self.panel, label="Enter Height:")
        main_sizer.Add(self.lbl_height, 0, wx.LEFT | wx.TOP, 15)
        
        height_sizer = wx.BoxSizer(wx.HORIZONTAL)
        self.txt_height = wx.TextCtrl(self.panel)
        height_sizer.Add(self.txt_height, 1, wx.EXPAND | wx.RIGHT, 10)
        
        units = ["Meters", "Centimeters", "Feet"]
        self.choice_unit = wx.Choice(self.panel, choices=units)
        self.choice_unit.SetSelection(0)
        height_sizer.Add(self.choice_unit, 0)
        
        main_sizer.Add(height_sizer, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 15)
        
        # 4. Calculate Button
        self.btn_calc = wx.Button(self.panel, label="Calculate BMI")
        self.btn_calc.Bind(wx.EVT_BUTTON, self.on_calculate)
        main_sizer.Add(self.btn_calc, 0, wx.ALL | wx.CENTER, 20)
        
        # 5. Result Display
        self.lbl_result = wx.StaticText(self.panel, label="Result will appear here", style=wx.ALIGN_CENTER)
        result_font = wx.Font(14, wx.FONTFAMILY_DEFAULT, wx.FONTSTYLE_NORMAL, wx.FONTWEIGHT_BOLD)
        self.lbl_result.SetFont(result_font)
        main_sizer.Add(self.lbl_result, 0, wx.ALL | wx.CENTER, 10)

        self.panel.SetSizer(main_sizer)
        self.Show()

    def on_calculate(self, event):
        try:
            weight_val = self.txt_weight.GetValue()
            height_val = self.txt_height.GetValue()
            unit_selection = self.choice_unit.GetStringSelection()
            
            weight = float(weight_val)
            height = float(height_val)
            
            if height <= 0 or weight <= 0:
                wx.MessageBox("Values must be positive!", "Error", wx.OK | wx.ICON_ERROR)
                return

            if unit_selection == "Centimeters":
                height = height / 100
            elif unit_selection == "Feet":
                height = height * 0.3048

            bmi = weight / (height ** 2)
            
            if bmi < 18.5:
                category = "Underweight"
                color = wx.Colour(100, 200, 255)
            elif 18.5 <= bmi <= 24.9:
                category = "Normal Weight"
                color = wx.Colour(50, 255, 50)
            elif 25 <= bmi <= 29.9:
                category = "Overweight"
                color = wx.Colour(255, 200, 0)
            else:
                category = "Obese"
                color = wx.Colour(255, 80, 80)
            
            self.lbl_result.SetLabel(f"BMI: {bmi:.2f}\n{category}")
            self.lbl_result.SetForegroundColour(color)
            self.lbl_result.Refresh()
            
        except ValueError:
            wx.MessageBox("Please enter valid numbers.", "Input Error", wx.OK | wx.ICON_ERROR)

if __name__ == "__main__":
    app = wx.App()
    frame = BMI_Frame()
    app.MainLoop()