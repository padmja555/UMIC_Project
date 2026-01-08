import random
import time

from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_church_NT(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    FIRSTNAME = ""
    CHURCHNUM = "12!@$%^&*()"
    EMAILADDRESS = "abc!@$^&*_+.com"
    BISHOPSFIRSTNAME="qwer1234"
    #MIDDLENAME ="!@#$%^&*()"
    CHURCHNAME ="St. George's Church"
    CHURCHPHONE = 12345678902234
    CHURCHWEBSITE = "www.yahoo.com"
    BUSINESSURL = "www.yahoo#$^&*!.com"
    #Fname = ""
    #Mname = ""
    #Burl = ""
    #Churchname=""
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_BR_Church_FLValidation(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        self.chromedriver.find_element(By.XPATH,  "//input[@id='churchName']").send_keys("St. $#Paul's Cathedral")
        time.sleep(1)
        churiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='church_name_error']")
        print("churiEle:",churiEle.text )
        #Invalid first name:
        if ( "Invalid church Name:" in churiEle.text ):
            print("Register your Church test passed ")
            #self.assertTrue(" Invalid first Church name is  created", True)
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone']").send_keys(123456789012)
        chuphoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='church_phone_error']")
        print("chuphoneEle:",chuphoneEle.text )
        #Invalid first name:
        if ( "Invalid church Phone:" in chuphoneEle.text ):
            print("Register your Church test passed ")
            #self.assertTrue(" Invalid first Church name is  created", True)
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-4']").send_keys("w23ww.yahoocom")
        webEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='church_url_error']")
        print("webEle:",webEle.text )
        #Invalid first name:
        if ( "Invalid url:" in webEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-3']").send_keys("abfd@123abccom")
        chremaiEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='church_email_error']")
        print("chremaiEle:",chremaiEle.text )
        #Invalid first name:
        if ( "Invalid email:" in chremaiEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[2]").send_keys("peter234")
        pasterfirstEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='pastor_firstname_error']")
        print("pasterfirstEle:",pasterfirstEle.text )
        #Invalid first name:
        if ( "Invalid Pastor First Name:" in pasterfirstEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[2]").send_keys("syam234")
        pasterlastEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='pastor_lastname_error']")
        print("pasterlastEle:",pasterlastEle.text )
        #Invalid first name:
        if ( "Invalid Pastor Last Name:" in pasterlastEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[2]").send_keys(1234567890123)
        pasterphoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='pastor_phone_error']")
        print("pasterphoneEle:",pasterphoneEle.text )
        #Invalid first name:
        if ( "Invalid Pastor's phone:" in pasterphoneEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH,"//input[@id='bishopFirstName']").send_keys("Yasu123")
        BishopEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_firstname_error']")
        print("BishopEle:",BishopEle.text )
        #Invalid first name:
        if ( "Invalid first name: " in BishopEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopLastName']").send_keys("syam345")
        BishoplastEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_lastname_error']")
        print("BishoplastEle:",BishoplastEle.text )
        #Invalid first name:
        if ( "Invalid last name: " in BishoplastEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopPhone']").send_keys(944188217712)
        BishopphoneEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_phone_error']")
        print("BishopphoneEle:",BishopphoneEle.text )
        #Invalid first name:
        if ( "Invalid bishop Phone: " in BishopphoneEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='addressLine'])[1]").send_keys("@#$%^&*()!,hyd[]")
        addressEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_phone_error']")
        print("addressEle:",addressEle.text )
        #Invalid first name:
        if ( "Invalid bishop Phone: " in addressEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)
        self.chromedriver.find_element(By.XPATH, "//input[@id='zipcode-2']").send_keys(1234567)
        zipcodeEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='church_zip_error']")
        print("zipcodeEle:",zipcodeEle.text )
        #Invalid first name:
        if ( "Invalid zip/postal code: " in zipcodeEle.text ):
            print("Register your Church test passed ")
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)


    def test_BRegistration_Church(self):
        # self.UMICBusiness_RegistrationPage()
        for i in range(4):
            CHURCHNAME = ["infosys12", "wipro$ert", "snapadeal$", "srasysT*Y^", "python"]
            curchname = random.choice(CHURCHNAME) + '-' + str(random.randrange(1, 100))
            subTestName = "_" + curchname
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Church" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.Curch_RegistrationPage(curchname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertTrue("Failed to  in  test UMIC BusinessRegistration Busimess Link  ", False)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def Curch_RegistrationPage(self, curchname ):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']")
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchName']").send_keys(curchname)
        churiEle=self.chromedriver.find_elements(By.XPATH, "//p[@wized='church_name_error']")
        print("brEle:", churiEle.text)
        #Invalid first name:
        if ( "Invalid first name:" in churiEle.text ):
            print("Register your Church test passed ")
            self.assertTrue(" Invalid first Church name is  created", True)
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

    def test_BR_ChurchBishopFLnameSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchName']").send_keys("STANS@Church")
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-4']").send_keys("www.google123@#.com")
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-3']").send_keys("abc@1234.com")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorFirstName-2']").send_keys("rafi")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorLastName-2']").send_keys("ravi")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorPhone-2']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//select[@id='field-3']").send_keys("Maryland Central Juridicition")
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopFirstName']").send_keys("peter")
        self.chromedriver.find_element(By.NAME, "bishopMiddleName").send_keys("sdf")
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopLastName']").send_keys("peter1")
        time.sleep(3)
        bisoplastEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_lastname_error']")
        print("brEle:", bisoplastEle.text)
        #Invalid first name:
        if ( "Invalid last name:" in bisoplastEle.text ):
            print("Register your Church test passed ")
            self.assertTrue("Church name is  created", True)
        else:
            print('Register your Church test failed ')
            self.assertFalse("Church name is than special characters.Please create defect in JIRA", False)

    def test_BR_ChurchBishoplastnumSpecialChars(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopFirstName']").send_keys("peter")
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopLastName']").send_keys("peterwer")
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopPhone']").send_keys(23456123459)
        time.sleep(1)
        bishopphonemumEle=self.chromedriver.find_element(By.XPATH, "//p[@wized='bishop_phone_error']")
        print("brEle:", bishopphonemumEle.text)
        #Invalid first name:
        if ( "Invalid bishop Phone:" in bishopphonemumEle.text ):
            print("Register your Church test passed ")
            #self.assertTrue("Church name is  created", True)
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
