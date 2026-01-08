import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class BR_Businesss_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    BUSINESSNAME  = "working"
    Businessurl = "www.ggole.com"
    BUSINESSPHONENUM=1234567890001
    BUSINESSNAME1 ="wor56_@#"
    BUSINESSURL1 = "www.ggole.com1234erte"
    BUSINESSPHONENUM1 =234567891098764
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def Business_RegistrationPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("working")
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_url']").send_keys("www.google.com")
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
    def test_BRegistration_Business(self):
        self.Business_RegistrationPage()
        #self.chromedriver.find_element(By.XPATH,"//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
        brEle=self.chromedriver.find_element(By.XPATH, "//h1[@class='heading-style-h2']")
        print("brEle:", str(brEle))
        if (brEle == "Register your business"):
            print("Register your business test passed ")
        else:
            print('Register your businesst test failed ')
    def test_BR_BusinessNameSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.Business_RegistrationPage(self.BUSINESSNAME1,self.BUSINESSURL, self.BUSINESSPHONENUM)
        time.sleep(2)
        busiEle=self.chromedriver.find_element(By.XPATH, "//p[@class='form_error is-invalid']")
        print("brEle:", str(busiEle))
        if (busiEle == "Business name is created"):
            print("Register your business test passed ")
            self.assertTrue("Business name is  created", True)
        else:
            print('Register your businesst test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

    def test_Business_Registration_wrongBName(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(7)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(self.BUSINESSNAME1)
        print("This is business name:", self.BUSINESSNAME1)

        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_url']").send_keys("www.google.com")
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='business_description']").send_keys("description")
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,
                                       "//input[@id='business_addressLine1']").send_keys(
            "hyderabad")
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
        businessEle=self.chromedriver.find_element(By.XPATH, "//p[@class='form_error is-invalid']")
        print("businessEle Value:" + businessEle.text)
        if businessEle.text != "Invalid business Name":
            self.assertFalse("Failed in Invalid  Business Name to UMIC", False)
        else:
            self.assertTrue("Sucessfully  Business Name in", True)


    '''
    def test_BR_BusinessName_SpecialChars(self):
        self.Business_RegistrationPage(self.BUSINESSNAME1, self.BUSINESSURL, self.BUSINESSPHONENUM)
        busElement=self.chromedriver.find_element(By.XPATH, "//p[@class='form_error is-invalid']")
        print("busElement:" + busElement)
        if (busElement != "Business register has been registration  "):
            print("Register your business test failed ")
            self.assertTrue("Buiness name does not take special charcter Please create defect in JIRA",True)
        elif busElement == "Business register has been registration":
            self.assertFalse('Business register test passed', False)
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