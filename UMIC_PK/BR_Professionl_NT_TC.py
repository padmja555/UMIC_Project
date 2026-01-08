import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils import CommonUtils
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_Profession_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    FIRSTNAME = "!@$^&*()"
    PROFESSIONNUM = "12!@$^&*()"
    EMAILADDRESS = "abc!@$^&*_+.com"
    FIRSTNAME="qwer1234"
    CHURCHNAME ="St. George's Church"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")
    def test_BR_Profession_FLValidation(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        self.chromedriver.find_element(By.XPATH,  "//input[@id='professionName-2']").send_keys("Software@")
        time.sleep(5)
        professionEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_name_error']")
        print("brEle:", professionEle.text)
        #Invalid first name:
        if ( "Invalid profesison Name:" in professionEle.text ):
            print("Register your profession test passed ")
            #self.assertTrue("Church name is  created", True)
        else:
            print('Register your profession test failed ')
            self.assertFalse("profession name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='addressLine'])[2]").send_keys("Hyderabad, flat no@")
        addresslineEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_addressLine1_error']")
        print("addresslineEle:", addresslineEle.text)
        # Invalid first name:
        if ("Invalid address:" in addresslineEle.text):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='zipcode-2'])[2]").send_keys(1234567)
        postalEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_zip_error']")
        print("postalEle:", postalEle.text)
            # Invalid first name:
        if ("Invalid zip/postal code:" in postalEle.text):
            print("Register your profession test passed ")
        else:
            print('Register your profession test failed ')
            self.assertFalse("profession name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchName-2'])[2]").send_keys("St. $George's Church")
        churchEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_church_name_error']")
        print("churchEle:", churchEle.text)
            # Invalid first name:
        if ("Invalid church name:" in churchEle.text):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchPhone-2'])[2]").send_keys(234567890223)
        churchphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_church_phone_error']")
        print("churchphoneEle:", churchphoneEle.text)
            # Invalid first name:
        if ("Invalid church phone:" in churchphoneEle.text):
            print("Register your Churchphone test passed ")
        else:
            print('Register your ChChurchphone test failed ')
            self.assertFalse("profession name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='pastorFirstName-2'])[3]").send_keys("peterprasad.123")
        pastorFNameEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_pastor_firstname_error']")
        print("pastorFNameEle:", pastorFNameEle.text)
            # Invalid first name:
        if ("Invalid first name:" in pastorFNameEle.text):
            print("Register your profession  pastorFName test passed ")
        else:
            print('Register your profession test failed ')
            self.assertFalse("profession name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='pastorLastName-2'])[3]").send_keys("prasad123")
        pastorLNameEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_pastor_lastname_error']")
        print("pastorLNameEle:", pastorLNameEle.text)
            # Invalid first name:
        if ("Invalid last name:" in pastorLNameEle.text):
            print("Register your profession pastorLName test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("profession name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchPhone-2'])[2]").send_keys(949294441778)
        pastorphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_pastor_phone_error']")
        print("pastorphoneEle:", pastorphoneEle.text)
            # Invalid first name:
        if ("Invalid phone:" in pastorphoneEle.text):
            print("Register your profession pastorLNumber test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("profession number is than special characters.Please create defect in JIRA", False)


        self.chromedriver.find_element(By.XPATH,"(//input[@id='bishopFirstName-2'])[2]").send_keys(
            "bisc123hof")
        bishopFNEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_bishop_firstname_error']")
        print("bishopFNEle:", bishopFNEle.text)
            # Invalid first name:
        if ("Invalid first name:" in bishopFNEle.text):
            print("Register your profession bishopFN test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='bishopLastName-2'])[2]").send_keys(
            "Yepiskopov123")
        bishopLNEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_bishop_lastname_error']")
        print("bishopLNEle:", bishopLNEle.text)
            # Invalid first name:
        if ("Invalid last name:" in bishopLNEle.text):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH,"(//input[@id='bishopLaststName-2'])[2]").send_keys(
            94418821777)
        bishopphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='profession_bishop_phone_error']")
        print("bishopphoneEle:", bishopphoneEle.text)
            # Invalid first name:
        if ("Invalid phone:" in bishopphoneEle.text):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)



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
