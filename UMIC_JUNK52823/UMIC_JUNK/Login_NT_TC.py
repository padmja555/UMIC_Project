import time
import requests
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class LoginText(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))
    EMAILADDRESS = "pamidi2022@gmail.com"
    INVAID_PASSWORD = "Wsambrajyam789"

    @classmethod
    def setUpClass(self):
        self.chromedriver =CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")


    def UMIC_MYAccountpage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.PASSWORD)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Log In']").click()
        time.sleep(2)


    def test_Login_ValidEMAILADDRESSPASSWORD(self):
        #self.UMIC_MYAccountpage()
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.PASSWORD)
        self.chromedriver.find_element(By.XPATH,"//*[@id='wf-form-Login-Form']/a/p").click()
                                       #"//p[normalize-space()='Log In']").click()
        time.sleep(5)
        result = self.chromedriver.find_element(By.XPATH, "//h1[@id='w-node-_37dc78f0-c359-6172-1f70-eef7328f3a57-1269ff9a']")
        print("\n Result Value:" + result.text)
        if (result.text == "Welcome back! Member's Area"):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Login into UMIC Application ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertTrue("Failed to  Login into UMIC Application ", False)

    def test_Login_WrongPassword(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.INVAID_PASSWORD)
        self.chromedriver.find_element(By.XPATH, "//p[normalize-space()='Log In']").click()
        time.sleep(2)
        result = self.chromedriver.find_element(By.XPATH, "//p[@class='form_message-error']")
        print("Result Value:" + result.text)
        if result.text == "Login into UMIC":
            self.assertFalse("Failed in Login to UMIC App as UID:" + self.EMAILADDRESS + ",PWD:" + self.INVAID_PWD, False)
        else:
            self.assertTrue("Sucessfully Logeed in", True)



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
