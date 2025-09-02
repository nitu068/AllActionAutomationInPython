import configparser
config=configparser.RawConfigParser()
config.read("H:\AutomationProjectWithSeleniumInPiCharm\AllActionAutomationInPython\\Configurations\\config.ini")

class ReadConfig:

    @staticmethod
    def getApplicationUrl():
        url=config.get('settings','AppUrl')
        return url