import random
import time

from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_Business_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    BUSINESSNAME = "srasys$123"
    BUSINESSNUM=  12345678901
    #FIRSTNAME = "!@#$%^&*()"
    CHURCHNUM = 123456789012
    EMAILADDRESS = "abc!@$-&*.com"
    BISHOPSFIRSTNAME="qwer1234"
    #MIDDLENAME ="!@#$%^&*()"
    CHURCHNAME ="St. George's Church$"

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")
    def test_BR_NamePhone(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(self.BUSINESSNAME)

        busiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_name_error']")
        print("brEle:", busiEle.text)
        #Invalid first name:
        if ( "Invalid business Name:" in busiEle.text):
            print("Register your Business test passed ")
            screenShotName = "test_BR_NamePhone"  + ".png"
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(self.BUSINESSNUM)
        phoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_phone_error']")
        print("brEle:", phoneEle.text)
        if ( "Invalid business Phone:" in phoneEle.text ):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'])[2]").send_keys("a3@.abc.com")
        emailEle= None
        #emailData=False
        #If the test positive sceniario 53 line is un comment
        try:
            emailEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_email_error']")
        except:
            print("emailEle is not found")
        print("emailEle:", emailEle.text)
        #Invalid first name:
        if ( "Invalid email:" in emailEle.text):
            print("Register your Business test passed ")
        else:
        #elif(emailData != True):
        #If the test positive sceniario 63 line is un comment
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(123456)
        zipcodeEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_zip_error']")
        print("zipcodeEle:", zipcodeEle.text)
        if ( "Invalid zip/postal code:" in zipcodeEle.text ):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[1]").send_keys("ST.ANS Church12")
        churnaEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_church_name_error']")
        print("churnaEle:", churnaEle.text)
        if ( "Invalid church name:" in churnaEle.text ):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business church num is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH,
                                       "//div[@id='w-node-c1f769c5-1ffd-d0c2-18df-d128391ab8a1-eb9cff9f']//input[@id='churchPhone-2']").send_keys(12345678900)
                                       #"(//input[@id='churchPhone-2'])[1]").send_keys(12345678900)
        chphoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_church_phone_error']")
        print("chphoneEle:", chphoneEle.text)
        if ("Invalid church phone:" not in chphoneEle.text):
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        else:
            print("Register your Business test passed ")

        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[1]").send_keys("peter123")
        pastFNEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_pastor_firstname_error']")
        print("pastFNEle:", pastFNEle.text)
        if ( "Invalid first name:" in pastFNEle.text ):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[1]").send_keys("Pastor123")
        pastlNEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='business_pastor_lastname_error']")
        print("pastlNEle:", pastlNEle.text)
        if ("Invalid last name:" in pastlNEle.text):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[1]").send_keys(12345678901)
        pastphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='business_pastor_phone_error']")
        print("pastphoneEle:", pastphoneEle.text)
        if ("Invalid phone:" in pastphoneEle.text):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopFirstName-2'])[1]").send_keys("PaulRamankutty123")
        bishoplastEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='business_bishop_firstname_error']")
        print("bishopfneEle:", bishoplastEle.text)
        if ("Invalid first name:" in bishoplastEle.text):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopPhone-2'])[1]").send_keys(9441882188213)
        bishopphoneEle = self.chromedriver.find_element(By.XPATH, "//p[@wized='business_bishop_phone_error']")
        print("bishopphoneEle:", bishopphoneEle.text)
        if ("Invalid phone:" in bishopphoneEle.text):
            print("Register your Business test passed ")
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)


    def test_BR_Business_FLValidation(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(self.BUSINESSNAME)

        busiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_name_error']")
        print("brEle:", busiEle.text)
        #Invalid first name:
        if ( "Invalid business Name:" in busiEle.text):
            print("Register your Business test passed ")
            self.assertTrue("Business name is  created", True)
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

    def test_BR_Business_FLValidation(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(self.BUSINESSNUM)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("srasys1")

        phoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_phone_error']")
        print("brEle:", phoneEle.text)
        #Invalid first name:
        if ( "Invalid business Phone:" in phoneEle.text ):
            print("Register your Business test passed ")
            self.assertTrue("Business name is  created", True)
        else:
            print('Register your Business test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)
    '''
    def test_BRegistration_BChurnameName(self ):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("Business")
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH,
                                       "(//input[@id='business_url'])[1]").send_keys("www.yahoo.com")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'])[2]").send_keys("abc@abc.com")
    '''
    def test_BRegistration_Business(self):
        #self.chromedriver.get(self.UMICURL)
        for i in range(7):
            BUSINESSNAME = ["infosys", "wipro", "snapadea$l", "srasys", "python"]
            businessname = random.choice(BUSINESSNAME) + '-' + str(random.randrange(1, 100))
            BUSINESSNUM = [1111111111,2222222222,3333333339, 4444444444,5555555555]
            businessnum = random.choice(BUSINESSNUM)
            CHURCHNAME = "Basili$caJesus", "ReisMagos$", "Church@123"
            churchname =random.choice(CHURCHNAME)
            PASTORNAME = ["Titusj", "Kali Charan $Banerjee", " Krishna Mohan Banerjee123@", "Amrit Kaur"]
            pastorname = random.choice(PASTORNAME)
            subTestName = "_" + businessname  + "" + str(businessnum) + "" + churchname
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Business" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.BRegistrationpage(businessname,businessnum, churchname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC BusinessRegistration Busimess Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def test_BRegistration_Business(self):
        self.chromedriver.get(self.UMICURL)
        for i in range(6):
            BUSINESSNAME = ["infosys", "wipro", "snapadeal", "srasys", "python"]
            businessname = random.choice(BUSINESSNAME) + '-' + str(random.randrange(1, 100))
            BUSINESSNUM = [1111111111,2222222222,3333333333, 4444444444,5555555555]
            businessnum = random.choice(BUSINESSNUM)
            time.sleep(2)
            BUSINESSEMAIL= ["abc@abc.com", "asdf12.com", "vathi@qwe.com"]
            businessemail=random.choice(BUSINESSEMAIL)
            SERVICEOFFER= ["12wer,", "xcv$", "asdfg", "qwertyu55"]
            servicoffer= random.choice(SERVICEOFFER)
            CHURCHNAME = ["Basilica@ of34Bom Jesus@", "Reis Magos Church123"]
            churname =random.choice(CHURCHNAME)
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(businessname)
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(businessnum)
                                       #"(//input[@id='businessPhone'])[1]").send_keys(businessPhone)
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'][1])").send_keys("www.yahoo.com")
            self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-_8e1a8b80-c215-8509-c5ed-d14a4799046b-eb9cff9f']//div[4]//input[1]").send_keys("abc123@abc.com")
            self.chromedriver.find_element(By.XPATH, "(//textarea[@id='business_description'])[1]").send_keys("businessdescription")
            self.chromedriver.find_element(By.XPATH, "//textarea[@placeholder='Describe what services you offer…']").send_keys("busi@#$7890!n")
            self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[1]").send_keys(churname)
            time.sleep(5)
            churchEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_church_name_error']")
            print("brEle:", churchEle.text)
            #Invalid first name:
            if ( "Invalid church name" in churchEle.text ):
                print("Register your Church name test passed ")
                #self.assertTrue("Church nameis  created", True)
            else:
                print('Register your Church name test failed ')
                self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

    def test_BRegistration_ChurnameName(self ):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("Business")
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH,
                                       "(//input[@id='business_url'])[1]").send_keys("www.yahoo.com")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'])[2]").send_keys("abcabc.com")
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='business_description']").send_keys(
            "businessdescription")
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "(//textarea[@id='business_description'])[2]").send_keys("servicoffer")
        self.chromedriver.find_element(By.XPATH, " //input[@id='business_addressLine1']").send_keys("hyd")
        time.sleep(2)
        dropdownEle = self.chromedriver.find_element(By.XPATH, "//select[@id='business_state']")
        businessDroplen = self.chromedriver.find_elements(By.XPATH, "//select[@id='business_state']//option").__len__()
        state_index = random.randrange(0, businessDroplen)
        print("stateindex:", state_index)
        option = dropdownEle.find_element(By.XPATH, "//select[@id='business_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(2)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Chicago")
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(12345)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[1]").send_keys("Stans church")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchPhone-2'])[1]").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[1]").send_keys("peter")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[1]").send_keys("vijaya1")
        time.sleep(2)
        pastorEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_pastor_lastname_error']")
        print("brEle:", pastorEle.text)
        #Invalid first name:
        if ( "Invalid last name: " in pastorEle.text ):
            print("Register your Business pastor last name test passed ")
            #self.assertTrue("Business pastor last name is  created", True)
        else:
            print('Register your Business name test failed ')
            self.assertFalse("Business pastor las name is than special characters.Please create defect in JIRA", False)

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
