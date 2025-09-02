import random
import string
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select


class GuiElement:
    def __init__(self,driver):
        self.driver=driver
    textbox_name_xpath="//input[@id='name']"
    textbox_email_xpath = "//input[@id='email']"
    textbox_phone_xpath = "//input[@id='phone']"
    textbox_address_xpath = "//textarea[@id='textarea']"
    radiobtn_male_xpath="//input[@id='male']"
    radiobtn_female_xpath = "//input[@id='female']"
    dropdown_country_xpth="//select[@id='country']"
    checkbox_xptah="//input[@type='checkbox']"
    color_list_xpath="//select[@id='colors']"
    animal_list_xpath="//select[@id='animals']"
    datepicker1_id="datepicker"
    datepicker_xpath="//input[@id='txtDate']"
    def generate_random_email(self):
        username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        domain = random.choice(['gmail.com', 'yahoo.com', 'outlook.com', 'example.com'])
        return f"{username}@{domain}"

    def generate_phone_number(self):
        first_digit = str(random.choice([6, 7, 8, 9]))
        remaining_digits = ''.join(str(random.randint(0, 9)) for _ in range(9))
        return first_digit + remaining_digits
    def setName(self,name):
        self.driver.find_element("xpath",self.textbox_name_xpath).clear()
        self.driver.find_element("xpath",self.textbox_name_xpath).send_keys(name)
    def setEmail(self):
        print("email:",self.generate_random_email)
        self.driver.find_element("xpath",self.textbox_email_xpath).clear()
        self.driver.find_element("xpath", self.textbox_email_xpath).send_keys(self.generate_random_email())
    def setPhone(self):
        print("phone:",self.generate_phone_number())
        self.driver.find_element("xpath", self.textbox_phone_xpath).clear()
        self.driver.find_element("xpath", self.textbox_phone_xpath).send_keys(self.generate_phone_number())
    def setAddress(self, address):
        self.driver.find_element("xpath", self.textbox_address_xpath).clear()
        self.driver.find_element("xpath", self.textbox_address_xpath).send_keys(address)
    def setRadioButton(self):
        self.driver.find_element("xpath",self.radiobtn_male_xpath).click()
    def selectCountryFromDropDown(self,country):
        dropdown = Select(self.driver.find_element("xpath",self.dropdown_country_xpth))
        dropdown.select_by_visible_text(country)
    def selectColourFromList(self,colour):
        colorList = Select(self.driver.find_element("xpath", self.color_list_xpath))
        colorList.select_by_index(1)
    def selectAnimalFromList(self,animal):
        animalList=Select(self.driver.find_element("xpath",self.animal_list_xpath))
        animalList.select_by_visible_text(animal)
    def selectCheckbox(self):
        checkboxes=self.driver.find_elements("xpath",self.checkbox_xptah)
        for checkbox in checkboxes:
            value=checkbox.get_attribute("value")
            if(value == "monday" or value=="thursday"):
                if not checkbox.is_selected():
                    checkbox.click()
    def setDate1(self,monthYear,day):
        self.driver.find_element("id",self.datepicker1_id).click()
        # Step 2: Navigate to June 2025
        while True:
            month_year = self.driver.find_element(By.CLASS_NAME, "ui-datepicker-title").text
            print("Current month:", month_year)

            if month_year == monthYear:
                break
            else:
                # Click next button
                self.driver.find_element(By.CLASS_NAME, "ui-datepicker-next").click()
                time.sleep(0.5)

        # Step 3: Click the date 25
        dates = self.driver.find_elements("xpath", f"//a[normalize-space()='{day}']")
        for date in dates:
            if date.is_displayed():
                date.click()
                print("Clicked on "+day+" "+monthYear)
                break
    def setDate2(self,target_day, target_month, target_year):
            # Step 1: Click the datepicker input field
            self.driver.find_element("xpath", self.datepicker_xpath).click()  # Update with actual ID if needed
            time.sleep(0.5)

            # Step 2: Loop until correct month and year is shown
            while True:
                year_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "ui-datepicker-year"))
                current_year = year_dropdown.first_selected_option.text.strip()

                # Get selected month
                month_dropdown = Select(self.driver.find_element(By.CLASS_NAME, "ui-datepicker-month"))
                current_month = month_dropdown.first_selected_option.text.strip()[:3]
                print(f"Current Calendar: {current_month} {current_year}")

                # If desired month and year are visible, break
                if current_month == target_month and current_year == target_year:
                    break

                # Decide whether to go forward or backward
                months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

                current_index = months.index(current_month)
                target_index = months.index(target_month)

                if(current_year != target_year):
                    year_dropdown.select_by_visible_text(target_year)
                    current_year=target_year
                    time.sleep(1)

                if int(current_year) < int(target_year) or (
                        int(current_year) == int(target_year) and current_index < target_index):
                #if(current_index < target_index):
                    self.driver.find_element(By.CLASS_NAME, "ui-datepicker-next").click()
                else:
                    self.driver.find_element(By.CLASS_NAME, "ui-datepicker-prev").click()

                time.sleep(0.5)

            # Step 3: Click the target day
            day_xpath = f"//a[normalize-space()='{target_day}']"
            self.driver.find_element(By.XPATH, day_xpath).click()
            print(f"Selected: {target_day} {target_month} {target_year}")

