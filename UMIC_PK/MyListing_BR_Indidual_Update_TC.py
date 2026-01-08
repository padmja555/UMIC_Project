import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class MemArea_MLIndidual_TC(unittest.TestCase):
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

    def test_ChruchLS(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Individual']").click()
        time.sleep(2)
        #self.chromedriver.find_element(By.ID, "name").click()
        self.chromedriver.find_element(By.XPATH,"//a[@wized='mylisting_individual_update']").click()
        self.chromedriver.find_element(By.XPATH,
                                      #"(//input[@id='zipcode-2'])[3]").send_keys(21043)
                                       "//input[@id='zipcode-2']").send_keys(21043)
        zipcodeEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_zip_update_error']")
        print("zipcodeEle:", zipcodeEle.text)
        #Invalid first name:ized='bis
        if ( "Error: error message" in zipcodeEle.text ):
            print('update your indidual postcode test failed ')
            self.assertFalse("indidual postcode  than Please create defect in JIRA", False)
        else:
            print("update  indidual postcode test passed ")
            self.assertTrue("Church name is  created", True)

        '''
        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").clear()
        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").send_keys("Dayana")
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone']").clear()
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone']").send_keys(8976543210)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone-3']").clear()
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone-3']").send_keys("Software")
        self.chromedriver.find_element(By.XPATH," //input[@id='churchName-2'])[3]").clear()
        self.chromedriver.find_element(By.XPATH," //input[@id='churchName-2'])[3]").send_keys("Infant Jesus")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchPhone-2'])[3]").clear()
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchPhone-2'])[3]").send_keys(6789078945)
        self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Update']").click()
        result = self.chromedriver.find_element(By.XPATH, "//h1[@wized='mylistings']")
        print("Verficationresult:", result.text)
        time.sleep(4)
        if (result.text == "My Listings"):
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly My Listings Application UMIC  ", True)
        else:
                print("\n Inside else:" + result.text)
        print("I completed every thing")
        '''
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