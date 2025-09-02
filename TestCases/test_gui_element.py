import time

from PageObjects.GuiElement import GuiElement
from Utilities.customLogger import LogGen

from Utilities.readProperties import ReadConfig


class Test_001_GuiElement:
    baseUrl = ReadConfig.getApplicationUrl()
   # logger = LogGen.loggen()

    def test_gui_element(self,setup):
        self.driver = setup
        self.driver.get(self.baseUrl)
        self.objGe = GuiElement(self.driver)
        print("started")
        self.objGe.setName("Ankit")
        print("print name")
        self.objGe.setEmail()
        self.objGe.setPhone()
        self.objGe.setAddress("ABC")
        self.objGe.setRadioButton()
        self.objGe.selectCheckbox()
        self.objGe.selectCountryFromDropDown("India")
        self.objGe.selectColourFromList("Green")
        self.objGe.selectAnimalFromList("Deer")
        self.objGe.setDate1("July 2025","7")
        self.objGe.setDate2("7","Jul","2025")
        time.sleep(5)