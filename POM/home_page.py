import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from object_repository.homepage_loc import HomePageLocators

home_loc=HomePageLocators()

class HomePage:

    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)
        self.ac = ActionChains(driver)

    def click_login_link(self):
        self.driver.find_element(*home_loc.login_link).click()
        time.sleep(2)

    def verify_successfull_login(self):
        self.wait.until(EC.visibility_of_element_located((home_loc.logout_link)))
        time.sleep(2)


    def hover_to_computers(self):
        computers = self.driver.find_element(*home_loc.computers)
        self.ac.move_to_element(computers).perform()
        time.sleep(1)

    def click_on_desktop(self):
        self.driver.find_element(*home_loc.desktop).click()
        time.sleep(2)



'''
Notes: Here since we are passing setup as a parameter(in test_demowebshop .py which is the main execution file) when creating an object for HomePage class
we are defining init() with driver as a variable.setup() has the actual browser reference that is Webdriver.Chrome
self.driver-->setup-->driver='webdriver.chrome'

No use of executing this file because it wont perform any operation. If we want to make use of the class we are creating an object and 
then access the atts through obj.


since we are passing setup as a parameter(which has actual browser ref) we are defining __init__()


'''