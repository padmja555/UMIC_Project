import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from Utils.CommonUtils import CommonUtils

class BR_Businesss_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    BUSINESSNAME = "srasys12"
    BUSINESSURL = "WWW.google"
    Bname = ""
    Burl = ""

    #BUSINESSNAME="srasys.12_"

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")
    def test_Business(self):
        for i in range(10):
            self.Bname = self.BUSINESSNAME
            self.BUSINESSURL = self.Burl
            if (i > 0):
                if (i % 2 == 0):
                    self.BUSINESSNAME = self.Bname + CommonUtils.randomStringwithDigitsAndSymbols(10)
                else:
                    self.BUSINESSURL = self.Burl + CommonUtils.randomStringwithDigitsAndSymbols(10)
            subTestName =  "_" + self.BUSINESSNAME + "_" + self.BUSINESSURL
            with self.subTest (subTestName):
                screenShotName = "Test_Login" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                print("Eadress:" + self.Bname + ",PASSWORD:" + self.Burl)
                try:
                    self.Business_RegistrationPage(self.Bname, self.Burl)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Faild in  Login into MeReg ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def test_BRegistration_Business(self):
        #self.UMICBusiness_RegistrationPage()
        for i in range(7):
            BUSINESSNAME = ["infosys12#", "wipro$ert", "snapadeal#$%", "srasysTY%^", "python"]
            businessname = random.choice(BUSINESSNAME) + '-' + str(random.randrange(1, 100))
            subTestName = "_" + businessname
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Business" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.Business_RegistrationPage(businessname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertTrue("Failed to  in  test UMIC BusinessRegistration Busimess Link  ", False)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def Business_RegistrationPage(self, BUSINESSNAME, BUSINESSURL):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(BUSINESSNAME)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_url']").send_keys(BUSINESSURL)
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='business_description']").send_keys("description")
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,
                                       # "//input[@id='addressLine''] ").send_keys("Addresslane")
                                       "//input[@id='business_addressLine1']").send_keys(
            "hyderabad")
        #self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Los Angeles")
        time.sleep(2)
        dropdownEle=self.chromedriver.find_element(By.XPATH,"//select[@id='business_state']")
        businessDroplen=self.chromedriver.find_elements(By.XPATH, "//select[@id='business_state']//option").__len__()
        state_index=random.randrange(0, businessDroplen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='business_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Chicago")
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(12345)
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH,"//a[@wized='business_submit']//p[contains(text(),'Register')]").click()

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
