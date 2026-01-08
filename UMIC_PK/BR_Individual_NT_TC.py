import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class BR_Individual_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    FIRSTNAME = "asdfg"
    LASTNAME = "asdf123"
    PROFESSIONNUM = "12!@#$%^&*()"
    EMAILADDRESS = "abc!@#$%^&*_+.com"
    FIRSTNAME = "qwer1234%"
    CHURCHNAME = "St. George's Church"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_BR_Individual_FLValidation(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[3]").send_keys("qwert1234$")
        churchEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_church_name_error']")
        print("brEle:", churchEle.text)
        # Invalid first name:
        if ("Invalid church name:" in churchEle.text):
            print("Register your Individua test passed ")
            #self.assertTrue("Church name is  created", True)
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

    def test_BR_IndividualNumSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorFirstName']").send_keys("syam")
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName']").send_keys("Ostia123")
        LastNameEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_lastname_error']")
        print("LastNameEle:", LastNameEle.text)
        # Invalid first name:
        if ("Invalid Last Name:" in LastNameEle.text):
            print("Register your Individua test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone']").send_keys(78934504275)
        phoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_phone_error']")
        print("phoneEle:", phoneEle.text)
        # Invalid first name:
        if ("Invalid phone:" in phoneEle.text):
            print("Register your Individua  phone test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Indidual phone is more  than  10 numbers .Please create defect in JIRA", False)
        #self.chromedriver.find_element(By.XPATH,"//input[@id='pastorPhone-3']").send_keys("Hardware12$")
        self.chromedriver.find_element(By.XPATH,"//form[@id='pastorRegistration']//input[@id='addressLine']").send_keys("Haware$@, 101,")
        addressEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_addressLine1_error']")
        print("addressEle:", addressEle.text)
        # Invalid first name:
        if ("Invalid address:" in addressEle.text):
            print("Register your Individua  phone test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,
                                      "(//input[@id='zipcode-2'])[3]").send_keys(1234567)
        zipcodeEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_zip_error']")
        print("zipcodeEle:", zipcodeEle.text)
        # Invalid first name:
        if ("Invalid zip/postal code:" in zipcodeEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchName-2'])[3]").send_keys("St.Pauls$")
        churchEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_church_name_error']")
        print("churchEle:", churchEle.text)
        # Invalid first name:
        if ("Invalid church name:" in churchEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchPhone-2'])[3]").send_keys(456321789034)
       # self.chromedriver.find_element(By.XPATH,"(//input[@id='churchName-2'])[3]").send_keys("St.Pauls$")
        chuphoEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_church_phone_error']")
        print("chuphoEle:", chuphoEle.text)
        # Invalid first name:
        if ("Invalid church phone:" in chuphoEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[4]").send_keys("Argentine123")
        pastorEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_pastor_firstname_error']")
        print("pastorEle:", pastorEle.text)
        # Invalid first name:
        if ("Invalid first name:" in pastorEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[4]").send_keys("")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[4]").send_keys("Argentine123")
        pastorLastEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_pastor_lastname_error']")
        print("pastorLastEle:", pastorLastEle.text)
        # Invalid first name:
        if ("Invalid last name:" in pastorLastEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[4]").send_keys(944188218855)
        pastorphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_pastor_phone_error']")
        print("pastorphoneEle:", pastorphoneEle.text)
        # Invalid first name:
        if ("Invalid phone:" in pastorphoneEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')

        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopFirstName-2'])[3]").send_keys("Palestrina123")
        bishopFNEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_bishop_firstname_error']")
        print("bishopFNEle:", bishopFNEle.text)
        # Invalid first name:
        if ("Invalid first name:" in bishopFNEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopLastName-2'])[3]").send_keys("Byssop567")
        bishopLNEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_bishop_lastname_error']")
        print("bishopLNEle:", bishopLNEle.text)
        # Invalid first name:
        if ("Invalid last name:" in bishopLNEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')

        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopPhone-2'])[3]").send_keys(837421482899)
        bishopphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_bishop_phone_error']")
        print("bishopphoneEle:", bishopphoneEle.text)
        # Invalid first name:
        if ("Invalid phone:" in bishopphoneEle.text):
            print("Register your Individual  phone test passed ")
        else:
            print('Register your Church test failed ')


    def BR_IndividuaFLnameSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
        self.chromedriver.find_element(By.XPATH, "///input[@id='pastorFirstName']").send_keys(self.FIRSTNAME)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName']").send_keys(self.LASTNAME)
        time.sleep(2)
        busiEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='individual_lastname_error']")
        print("brEle:", busiEle.text)
        # Invalid first name:
        if ("Invalid Last Name:" in busiEle.text):
            print("Register your lastname test passed ")
            self.assertTrue("Indidual name is  created", True)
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
