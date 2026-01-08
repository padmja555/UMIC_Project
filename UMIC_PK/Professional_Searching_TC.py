import random
import time
from selenium.webdriver.common.by import By
import unittest
from selenium.common import NoSuchElementException
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class MemArea_ML_Professionl_TC(unittest.TestCase):
    SCREENSHOT_PATH =  '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Rama"
    CANCELTEXTNAME = "I am testing text  cancel button is working or not"
    PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def UMIC_MYAccountpage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.PASSWORD)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/div/main/section/div/div/div/div/div[2]/div/form/a/p").click()
        time.sleep(2)
    def UMIC_MyListingPage(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH,"//div[@class='w-icon-dropdown-toggle']").click()
        time.sleep(3)
        #self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()

    def test_ProfessionlLS(self):
        self.UMIC_MyListingPage()
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Profession']").click()

        searchElelist = self.chromedriver.find_elements(By.XPATH,
                                                        "//div[@wized='mylisting_business_item']//p[@wized='mylisting_business_name']")
                            #"//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
        print("searchElelist:", len(searchElelist))
        for eleList in searchElelist:
            print("optionlist:" + eleList.text)
            print("optionlist:" + eleList.get_attribute('outerHTML'))
            #eleList.text
        self.chromedriver.find_element(By.ID, "name").send_keys("Doctor--65Li")
        self.chromedriver.find_element(By.ID, "name")
        # create alert object
        newEle = self.chromedriver.find_element(By.XPATH,
                                                 "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
        print("text:", newEle.text)

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        #self.chromedriver.close()
        #self.chromedriver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)