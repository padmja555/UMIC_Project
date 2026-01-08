import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename


class MemberMyListings_TC1(unittest.TestCase):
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

    #@unittest.skipIf(cfg.get("env") == "DEV or PROD", "Skip DEV or PROD env")
    def test_UMIC_MYAccountpagelisting_Information(self):
    #def UMIC_MyAccountpaggeListing_Information(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(5)
        #self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        self.chromedriver.find_element(By.XPATH,"//a[@class='nav_link w-nav-link w--current']").click()
                                       #"//a[normalize-space()='My Account']").click()
        time.sleep(3)
        listingEle = self.chromedriver.find_element(By.XPATH,
                                                    "//h1[@id='w-node-_37dc78f0-c359-6172-1f70-eef7328f3a57-1269ff9a']")
        print("listing of element:", listingEle)
        if (listingEle == "Welcome back! Member's Area"):
            print("Member's Area ")
        else:
            print(" not Member's Area ")
                                       #"//*[@id='w-dropdown-list-0']/a[1]").click()
    def UMIC_MyListingPage(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(5)
        #self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()
        ''''
    def test_UMICAccounting_MyListingsstatus(self):
        self.UMIC_MyListingPage()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "Status-2").click()
        Element = (self.chromedriver.find_element(By.ID, "Status-2"))
        drp = Select(Element)
        # count the niumber of option status
        print("list of status:", len(drp.options))
        statusOptionIndex = random.randrange(len(drp.options))
        print("selection option:", statusOptionIndex)
        myOption = drp.select_by_index(statusOptionIndex)
        time.sleep(5)
    '''
    def test_UMICAccounting_PastorsearchLisiting(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Pastor']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "name").send_keys("Chenna")

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        self.chromedriver.close()
        self.chromedriver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)

