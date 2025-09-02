import time

from selenium.webdriver import ActionChains


class MouseHover:
    def __init__(self,driver):
        self.driver=driver
    pointMe_xpath="//button[normalize-space()='Point Me']"
    mobile_xpath="//a[normalize-space()='Mobiles']"
    laptop_xpath="//a[normalize-space()='Laptops']"
    home_xpath="//div[@id='PageList2']//a[normalize-space()='Home']"
    udemy_xpath="//a[normalize-space()='Udemy Courses']"
    online_xpath="//a[normalize-space()='Online Trainings']"
    blog_xpath="//a[normalize-space()='Blog']"
    playwright_xpath="//a[normalize-space()='PlaywrightPractice']"
    def mouseHover(self):
        point_me=self.driver.find_element("xpath",self.pointMe_xpath)
        mobile=self.driver.find_element("xpath",self.mobile_xpath)
        laptop=self.driver.find_element("xpath",self.laptop_xpath)
        home = self.driver.find_element("xpath", self.home_xpath)
        udemy = self.driver.find_element("xpath", self.udemy_xpath)
        online = self.driver.find_element("xpath", self.online_xpath)
        blog = self.driver.find_element("xpath", self.blog_xpath)
        playwright = self.driver.find_element("xpath", self.playwright_xpath)
        action=ActionChains(self.driver)
        action.move_to_element(point_me).perform()
        time.sleep(2)
        action.move_to_element(mobile).perform()
        time.sleep(2)
        action.move_to_element(laptop).perform()
        time.sleep(2)
        action.move_to_element(home).perform()
        time.sleep(2)
        action.move_to_element(udemy).perform()
        time.sleep(2)
        action.move_to_element(online).perform()
        time.sleep(2)
        action.move_to_element(blog).perform()
        time.sleep(2)
        action.move_to_element(playwright).perform()
        time.sleep(2)
