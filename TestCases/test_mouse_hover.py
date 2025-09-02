from PageObjects.MouseHover import MouseHover
from Utilities.readProperties import ReadConfig


class Test_MouseHover:
    baseUrl=ReadConfig.getApplicationUrl()
    def test_mouse_hover(self,setup):
        self.driver=setup
        self.driver.get(self.baseUrl)
        self.mouseHoverObj=MouseHover(self.driver)
        self.mouseHoverObj.mouseHover()