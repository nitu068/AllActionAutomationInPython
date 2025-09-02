import time


class Alert:
    def __init__(self,driver):
        self.driver=driver

    simple_alert_xpath="//button[@id='alertBtn']"
    confirm_alert_xpath="//button[@id='confirmBtn']"
    prompt_alert_xpath="//button[@id='promptBtn']"
    msg_xpath="//p[@id='demo']"
    new_tab_xpath="//button[@onclick='myFunction()']"
    window_popup_xpath="//button[@id='PopUp']"
    def clickSimpleAlert(self):
        self.driver.find_element("xpath",self.simple_alert_xpath).click()
        alert=self.driver.switch_to.alert
        time.sleep(5)
        print("alert says",alert.text)
        alert.accept()

    def clickConfirmAlert(self):
        self.driver.find_element("xpath", self.confirm_alert_xpath).click()
        alert = self.driver.switch_to.alert
        time.sleep(5)
        print("alert says", alert.text)
        alert.dismiss()
    def clickPromptAlert(self):
        self.driver.find_element("xpath", self.prompt_alert_xpath).click()
        alert = self.driver.switch_to.alert
        name = "Nitu"
        alert.send_keys(name)
        print("Prompt text:", alert.text)
        time.sleep(2)
        expectedres=f"Hello {name}! How are you today?"
        alert.accept()
        actual=self.driver.find_element("xpath", self.msg_xpath).text
        print("Expected:", expectedres)
        print("Actual:", actual)
        if(actual==expectedres):
            return True
        else:
            return False
    def clickNewTab(self):
        self.driver.find_element("xpath",self.new_tab_xpath).click()
        # Switch to the new tab
        tabs = self.driver.window_handles
        self.driver.switch_to.window(tabs[1])  # Switch to the second tab

        # Now you're in the new tab; perform actions
        print("New tab title:", self.driver.title)
    def clickPopupWindow(self):
        self.driver.find_element("xpath",self.window_popup_xpath).click()
        # Get all window handles
        windows = self.driver.window_handles
        print("Windows:", windows)

        # Switch to the new window
        self.driver.switch_to.window(windows[1])

        # Do something in popup
        print("Popup Title:", self.driver.title)


