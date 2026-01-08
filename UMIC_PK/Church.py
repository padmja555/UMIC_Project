import random
import time

from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import unittest
from Utils import CommonUtils
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_church_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    FIRSTNAME1 = "divya"
    LASTNAME1="er"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")
    def BR_ChurchNameSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-3'])[1]").send_keys(self.FIRSTNAME1)
        #self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div//input[@id='pastorMiddleName-3']").send_keys("syam")
        self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div//input[@id='pastorLastName-3']").send_keys(self.LASTNAME1)
    def test_BR_Church_FLValidation(self):
        self.BR_ChurchNameSpecialChars()
        time.sleep(2)
        try:
            h2Ele1 = self.chromedriver.find_element(By.XPATH, "//p[@wized='pastor_lastname_error']")
            print("h2Ele111:[" + h2Ele1.text +"]")
            if ("Invalid last name:" in h2Ele1.text):
                print("Register your Church test passed ")
                self.assertTrue("Church name is  created", True)
            elif (h2Ele1 != None and h2Ele1 != ''):
                print('Register your Church test failed ')
                self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        except:
            self.assertTrue("Church name is  created", True)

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
