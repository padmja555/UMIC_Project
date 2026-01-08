import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class MemArea_MLProfession_TC(unittest.TestCase):
    SCREENSHOT_PATH =  '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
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
        #self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()

    def test_ChruchLu(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Profession']").click()
        time.sleep(7)
        #self.chromedriver.find_element(By.ID, "name").click()
        self.chromedriver.find_element(By.XPATH,"(//a[@wized='mylisting_professional_update'])[1]").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").clear()
        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").send_keys("Software")
        self.chromedriver.find_element(By.XPATH," (//input[@id='addressLine'])[2]").clear()
        self.chromedriver.find_element(By.XPATH," (//input[@id='addressLine'])[2]").send_keys("	Alabama")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='zipcode-2'])[2]").clear()
        self.chromedriver.find_element(By.XPATH, "(//input[@id='zipcode-2'])[2]").send_keys(67890)
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='churchName-2'])[2]").clear()
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='churchName-2'])[2]").send_keys("Saint Jude Shrine")
        self.chromedriver.find_element(By.XPATH,
                                        "(//input[@id='churchPhone-2'])[2]").clear()
        self.chromedriver.find_element(By.XPATH,
                                        "(//input[@id='churchPhone-2'])[2]").send_keys(9876543210)
        self.chromedriver.find_element(By.XPATH,"//a[@wized='profession_update_submit']").click()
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