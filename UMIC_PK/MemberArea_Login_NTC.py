from selenium.common import NoSuchElementException
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from Utils.CommonUtils import CommonUtils


class MemberArea_Login_NTC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    PASSWORD = "Sambrajyam$123"
    Eadress = ""
    Pwd = ""
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))

    @classmethod
    def setUpClass(self):
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("I am set up")
    def test_MeMLogin(self):
        for i in range(15):
            self.Eadress = self.EMAILADDRESS
            self.PASSWORD = self.Pwd
            if (i > 0):
                if (i % 2 == 0):
                    self.PASSWORD = self.Pwd + CommonUtils.randomStringwithDigitsAndSymbols(10)
                else:
                    self.EMAILADDRESS = self.Eadress + CommonUtils.randomStringwithDigitsAndSymbols(10)
            subTestName =  "_" + self.EMAILADDRESS + "_" + self.PASSWORD
            with self.subTest (subTestName):
                screenShotName = "Test_MeMLogin" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                print("Eadress:" + self.Eadress + ",PASSWORD:" + self.Pwd)
                try:
                    self.Login_UMIC(self.Eadress, self.Pwd)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Faild in  Login into MeReg ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)


    def Login_UMIC(self,EMAILADDRESS ,PASSWORD):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.PASSWORD)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Log In']").click()
                                      # "/html/body/div/main/section/div/div/div/div/div[2]/div/form/a/p").click()
        time.sleep(2)
        try:

            result = self.chromedriver.find_element(By.XPATH, "//h1[@id='w-node-_37dc78f0-c359-6172-1f70-eef7328f3a57-1269ff9a']")
            print("Result value:" + result.text)
            if ((self.EMAILADDRESS != self.Eadress or
                self.PASSWORD != self.Pwd) and
                 result.text == "Welcome back! Member's Area"):
                self.assertFalse("Faild in  Login into UMIC Account page ", False)

            if (result.text == "Welcome back! Member's Area"):
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly Login into UMIC Account page ", True)
            else:
                print("\n Inside else:" + result.text)
                #self.assertTrue("Failed to  Login into MeReg Workspace ", False)

        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            #pass
            self.assertTrue("Failed to  Login into Welcome back! Member's Area ", False)


    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        self.chromedriver.close()
        self.chromedriver.quit()
        print("Test Completed")


if __name__ == "__main__":
    unittest.main(verbosity=2)
