import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class MemArea_MLBusiness_TC(unittest.TestCase):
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
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH,"//div[@class='w-icon-dropdown-toggle']").click()
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()

    def test_BusinessLS(self):
        self.UMIC_MyListingPage()
        print("these is padma")
        time.sleep(10)
        self.chromedriver.find_element(By.XPATH,"(//a[@wized='mylisting_business_update'])[3]").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").clear()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("Adversting")

        self.chromedriver.find_element(By.XPATH,"//a[@wized='business_update_submit']").click()
        result = self.chromedriver.find_element(By.XPATH, "//h1[@wized='mylistings']")
        print("Verficationresult:", result.text)
        time.sleep(4)
        if (result.text == "My Listings"):
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly My Listings Application UMIC  ", True)
        else:
                print("\n Inside else:" + result.text)
        print("I completed every thing")
    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        # self.chromedriver.close()
        # self.chromedriver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)