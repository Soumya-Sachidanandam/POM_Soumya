import time
from object_repository.simplecomp_loc import SimpleCompPageLocators
simplecomp_loc = SimpleCompPageLocators()

class SimpleComputerPage:

    def __init__(self, driver):
        self.driver = driver

    def select_processor(self):
        self.driver.find_element(*simplecomp_loc.processor).click()
        time.sleep(1)

    def add_to_cart(self):
        self.driver.find_element(*simplecomp_loc.add_to_cart_btn).click()
        time.sleep(2)

    def close_noti(self):
        self.driver.find_element(*simplecomp_loc.close).click()
        time.sleep(2)

    def click_shopping_cart(self):
        self.driver.find_element(*simplecomp_loc.shopping_cart).click()
        time.sleep(2)











