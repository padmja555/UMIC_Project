import time
import requests
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class MYSignupPage_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Padmavathi"
    PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + cfg.get("SIGNUPRURL")

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()


    def test_SignUpPage(self):
        self.chromedriver.get(self.UMICURL)
        if (cfg.get("env") == "TEST"):
            print("This is executed")
            time.sleep(5)
            self.chromedriver.find_element(By.XPATH, "//input[@name='pastorFirstName']").send_keys("sri")
            self.chromedriver.find_element(By.XPATH, "//input[@name='pastorMiddleName']").send_keys("bhgj")
            self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName']").send_keys("kolla")
            self.chromedriver.find_element(By.XPATH, "//input[@id='field']").send_keys("padma")
            self.chromedriver.find_element(By.XPATH, "//input[@id='email-2']").send_keys(self.EMAILADDRESS)
            self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys("Sambrajyam$123")
            self.chromedriver.find_element(By.XPATH, "//input[@id='terms']").click()
            self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Sign Up']").click()

            result = self.chromedriver.find_element(By.XPATH, "//p[@class='form_switcher']")
            print("Verficationresult:", result.text)
            time.sleep(4)
            if (result.text == "Already have an account?"):
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly Sign of Application UMIC  ", True)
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
        print("inside tearDownClass()")
        #self.chromedriver.close()
        #self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)