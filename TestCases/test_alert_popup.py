import time

from PageObjects.Alert import Alert
from Utilities.readProperties import ReadConfig


class Test_002_AlertPopup:
    baseUrl = ReadConfig.getApplicationUrl()
   # logger = LogGen.loggen()

    def test_alert_popup(self,setup):
        self.driver = setup
        self.driver.get(self.baseUrl)
        self.objAlert = Alert(self.driver)
        #self.objAlert.clickSimpleAlert()
        #time.sleep(2)
        #self.objAlert.clickConfirmAlert()
        #time.sleep(2)
        #self.objAlert.clickPromptAlert()
        #assert self.objAlert.clickPromptAlert(),"error message"
        #self.objAlert.clickNewTab()
        self.objAlert.clickPopupWindow()
        time.sleep(2)

        