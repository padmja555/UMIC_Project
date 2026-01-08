import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_Businesss_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    BUSINESSNAME = "qwer3234#2"
    BUSINESSNUM= 12345678902234
    BUSINESSURL = "www.yahoo#$%^&*!.com"
    CHURCHNAME="Reis 123Magos Church, Goa"
    PASTORNAME = "joshsmith123#$%"
    PASTORNUM = 777777777777
    JURISDICTION = "12345SDFH%^&*("
    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")
    def test_BRegistration_Business(self):
        #self.chromedriver.get(self.UMICURL)
        for i in range(7):
            BUSINESSNAME = ["infosys", "wipro", "snapadeal", "srasys", "python"]
            businessname = random.choice(BUSINESSNAME) + '-' + str(random.randrange(1, 100))
            BUSINESSNUM = [11111111111,22222222222,3333333333333, 44444444444,5555555555555]
            businessnum = random.choice(BUSINESSNUM)
            PASTORNAME = ["Titusj", "Kali Charan Banerjee", " Krishna Mohan Banerjee", "Amrit Kaur"]
            pastorname = random.choice(PASTORNAME)
            subTestName = "_" + businessname  + "" + str(businessnum) + "" + pastorname
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Business" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.BRegistrationpage(businessname,businessnum,pastorname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC BusinessRegistration Busimess Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def BRegistrationpage(self,businessname, businessnum, pastorname):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        BUSINESSEMAIL= ["abc@abc.com", "asdf#12.com", "vathi@qwe.com"]
        businessemail=random.choice(BUSINESSEMAIL)
        SERVICEOFFER= ["12wer,", "xcv$#@", "asdfg", "qwertyu55"]
        servicoffer= random.choice(SERVICEOFFER)
        CHURCHNAME = ["Basilica of Bom Jesus", "Reis Magos Church123", "St. Catherine Church"]
        churname =random.choice(CHURCHNAME)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(businessname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(businessnum)
                                       #"(//input[@id='businessPhone'])[1]").send_keys(businessPhone)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'][1])").send_keys("www.yahoo.com")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-_8e1a8b80-c215-8509-c5ed-d14a4799046b-eb9cff9f']//div[4]//input[1]").send_keys("abc123@abc.com")
        self.chromedriver.find_element(By.XPATH, "(//textarea[@id='business_description'])[1]").send_keys("businessdescription")
        self.chromedriver.find_element(By.XPATH, "//textarea[@placeholder='Describe what services you offer…']").send_keys("busi@#$%^7890!n")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[1]").send_keys("Hyderabadchurch")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchPhone-2'])[1]").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[1]").send_keys("shuam345")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-_60c75608-f14e-f3e4-37a0-c64f45fecf27-45fecf27']//input[@id='pastorLastName-2']").send_keys("vijaya")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[1]").send_keys(3333333333)
        #self.chromedriver.find_element(By.XPATH, "//select[@id='field-3']").send_keys("Alabama")
        juri_index=2
        juridictionDropdown = self.chromedriver.find_element(By.XPATH, "//select[@id='field-3']")
        juridList = option = juridictionDropdown.find_elements(By.XPATH,
                                                               "//select[@id='field-3']/optgroup/option").__len__()
        print("Juridiction Length=" + str(juridList))
        juridictionDropdown.click()
        #juri_index = random.randrange(0,juridList)
        print("juri_index:" , juri_index)
        option = juridictionDropdown.find_element(By.XPATH,
                                                  "//select[@id='field-3']/optgroup/option[{}]".format(juri_index))
        option.click()

        ''''
        JurisdictionEle=self.chromedriver.find_element(By.XPATH, "//select[@id='field-3']")
        JurisdictionDroplen=self.chromedriver.find_elements(By.XPATH, "//select[@id='field-3']/optgroup/option").__len__()
        Jurisdic_index=random.randrange( JurisdictionDroplen)
        JurisdictionEle.click()
        print("stateindex:", Jurisdic_index)
        Jurisdictionoption=JurisdictionEle.find_element(By.XPATH, "//select[@id='field-3']/optgroup/option[{}]".format(Jurisdic_index))
        #print("Total option list.text:", Jurisdictionoption.text)
        Jurisdictionoption.click()
        '''
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH," (//input[@id='bishopFirstName-2'])[1]").send_keys("Bishop”")
        self.chromedriver.find_element(By.XPATH, " (//input[@id='bishopLastName-2'])[1]").send_keys("Bishoplast”")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopPhone-2'])[1]").send_keys(5555555557)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_addressLine1']").send_keys("Banglore")

                                       #"(//input[@id='id='business_addressLine1'])[1]").send_keys(addressline1)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Los Angeles")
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
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(12345)
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH,"//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
                                       #"//a[@wized='business_submit']//p[contains(text(),'Register')]").click()

    '''
    def test_BRegistration_BName(self ):
        self.chromedriver.get(self.UMICURL)
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(self.BUSINESSNAME)
        time.sleep(5)
        busiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_name_error']")
        print("brEle:", busiEle.text)
        #Invalid first name:
        if ( "Invalid bishop lastname:" in busiEle.text ):
            print("Register your Business name test passed ")
            self.assertTrue("Business nameis  created", True)
        else:
            print('Register your Business name test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

    def test_BRegistration_BURL(self):
            self.chromedriver.get(self.UMICURL)
            time.sleep(4)
            self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys("asdfghj")
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(1234567890123)
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_url']").send_keys(self.BUSINESSURL)
            self.chromedriver.find_element(By.XPATH, "//textarea[@id='business_description']").send_keys(
                "businessdescription")
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_addressLine1'])[1]").send_keys(self.CHURCHNAME)
            self.chromedriver.find_element(By.XPATH,"(//input[@id='business_addressLine2'])[1]").send_keys(55555555556)
            time.sleep(5)
            self.chromedriver.find_element(By.XPATH,"(//input[@id='business_addressLine2'])[1]").send_keys("joshsmith123#$%")
                                           #"(//input[@id='business_addressLine2'])[1]").send_keys(55555555556)
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_addressLine2'])[2]").send_keys(self.PASTORNAME)
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_addressLine2'])[3]").send_keys(self.PASTORNUM)
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_addressLine2'])[4]").send_keys(self.JURISDICTION)
            self.chromedriver.find_element(By.XPATH,"(//input[@id='business_addressLine2'])[5]").send_keys("josh123$%^&*")
            self.chromedriver.find_element(By.XPATH, "(//input[@id='business_addressLine2'])[6]").send_keys(
                "adsfg123$%^&&")
            
            self.chromedriver.find_element(By.XPATH, " (//input[@id='business_addressLine1'])[2]").send_keys("hyd")
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Los Angeles")
            time.sleep(2)
            dropdownEle = self.chromedriver.find_element(By.XPATH, "//select[@id='business_state']")
            businessDroplen = self.chromedriver.find_elements(By.XPATH,
                                                              "//select[@id='business_state']//option").__len__()
            state_index = random.randrange(0, businessDroplen)
            print("stateindex:", state_index)
            option = dropdownEle.find_element(By.XPATH,
                                              "//select[@id='business_state']//option[{}]".format(state_index))
            print("Total option list.text:", option.text)
            time.sleep(3)
            if (option is not None):
                option.click()
            time.sleep(3)
            self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(12345)
            time.sleep(1)
            regObj = self.chromedriver.find_element(By.XPATH,
                                                    "//a[@wized='church_submit']//p[contains(text(),'Register')]")
            if (regObj.is_enabled()):
                print(" is enabled ")
                #self.assertTrue("Buttion is enabled:", True)
            else:
                print(" is disabled")
                self.assertFalse("Buttion is enabled:", False)
            self.chromedriver.find_element(By.XPATH,
                        "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()

            time.sleep(2)
            churEle = self.chromedriver.find_element(By.XPATH, "//h1[@class='heading-style-h2']")
            # print("\n churEle Value:" )
            print("churEle Value:" + str(churEle))
            if (churEle.text == "Register your business"):
                print("Register your business test passed ")
                self.assertFalse("Business name is  created", False)
            else:
                print('Register your Business test failed ')
                self.assertTrue("Business name is than special characters.Please create defect in JIRA", True)
    def test_BRegistration_BName(self ):
        self.chromedriver.get(self.UMICURL)
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(self.BUSINESSNAME)
        time.sleep(5)
        busiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='business_name_error']")
        print("brEle:", busiEle.text)
        #Invalid first name:
        if ( "Invalid bishop lastname:" in busiEle.text ):
            print("Register your Business name test passed ")
            self.assertTrue("Business nameis  created", True)
        else:
            print('Register your Business name test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)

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