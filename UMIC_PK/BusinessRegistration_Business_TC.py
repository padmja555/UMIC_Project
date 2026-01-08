import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.UMICConstants import UMICConstants
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_Businesss_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    #EMAILADDRESS = "pamidi2021@yahoo.com"
    #PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))
    #UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def Login_UMIC(self,EMAILADDRESS ,PASSWORD):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(PASSWORD)
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Log In']").click()

    def BR_MemberArea(self):
        self.Login_UMIC("pamidi2021@yahoo.com", "Sambrajyam$123")
        memEle=self.chromedriver.find_element(By.XPATH, "//div[@class='my-account_info-wrapper']")
        if (memEle.text == "Welcome back! Member's Area"):
            print("\n Inside if:" + memEle.text)
            #self.assertTrue("Sucessfuly Login into UMIC Account page ", True)
        else:
            print("\n Inside else:" + memEle.text)
            # self.assertTrue("Failed to  Login into MeReg Workspace ", False)
        #self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()

    #@unittest.skipIf
    def test_BRegistration_Business(self):
        #self.chromedriver.get(self.UMICURL)
        for i in range(2):
            self.BR_MemberArea()
            print("self.UMICUR:" + self.UMICURL)
            self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()
            time.sleep(3)
            BUSINESSNAME = ["infosys", "wipro", "snapadeal", "srasys", "python"]
            businessname = random.choice(BUSINESSNAME) + '-' + str(random.randrange(1, 100))
            subTestName = "_" + businessname
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Business" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
                    self.Business_RegistrationPage(businessname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC BusinessRegistration Busimess Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                time.sleep(4)
    def Business_RegistrationPage(self, businessname):
        #self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        BUSINESSPHONE = [1234567895, 2345679823, 3456789123,8976543219,5643216789]
        businessPhone = random.choice(BUSINESSPHONE)
        #businessPhone= 1234567858
        BUSINESSURL = "www.google.com", "www.cnn.com", "www.katalon.com", "www.amazon.com", "www.flipkart.com"
        businessurl = random.choice(BUSINESSURL)
        BUSINESSEMAIL="abc@abf.com", "padma345@yahoo.com", "sri234@gamil.com"
        businessemail = random.choice(BUSINESSEMAIL)
        businessdescription = random.choice(UMICConstants.BUSINESSDESCRIPTION)
        SERVICEOFFER= ["12wer,", "xcv$#@", "asdfg", "qwertyu55"]
        servicoffer= random.choice(SERVICEOFFER)
        Addressline1 = ["Hyderabad", "Chennai", "Nellore", "Vijayawada", "kakinada"]
        addressline1 = random.choice(Addressline1)
        ADDRESLINE2 =["NewYork", "LosAngeles", "Chicago", "Houston", "Philadelphia"]
        addressline2 =random.choice(ADDRESLINE2)
        #addressline1 ="New York"
        time.sleep(2)
        POSTALCODE = [50040,34567, 78965, 23456, 78932]
        postalcode = random.choice(POSTALCODE)
        CHURCHNAME = ["BasilicaJesus", "ReisMagos Church123", "St.Catherine "]
        churname =random.choice(CHURCHNAME)
        CHURCHPHONE = [1234567890, 9876543214, 2345678919, 4563216789, 2134567893]
        Churchphone = random.choice(CHURCHPHONE)
        PASTORFITSTNAME = ["PaulRamankutty", "Vincent", "TFredrickPaul", "AThomas"]
        #PASTORFITSTNAME = [" PaulRamankutty", " Pradeep", "peter", "Rajan"]
        Pastorname = random.choice(PASTORFITSTNAME)
       # PASTORLASTNAME = [" Argentine", "PuertoRican", "heires", "Argentine", "Slovakia"]
        PASTORLASTNAME = ["Argentine", "PuertoRican", "heires", "shyam", "Slovakia"]
        Pastorlastname = random.choice(PASTORLASTNAME)
        PASTORPHONENUM = [1234567891, 9876543213, 1234567890, 2345678912, 2345678912]
        Pastorphonenum = random.choice(PASTORPHONENUM)
        BISHOPISFIRSTNAME = ["Ostia", "Albano", "Porto", "Santa", "Palestrina", "Frascati"]
        bishopisfirstname = random.choice(BISHOPISFIRSTNAME)
        BISHOPISMIDDLENAME = ["Franklin", "Graham", "Laurence", "Tucker", "Terrell"]
        bishopismiddlename = random.choice(BISHOPISMIDDLENAME)
        BISHOPISLASTNAME = ["bischof", "Evesque", "Yepiskopov", "Byssop", "Lefwinus"]
        Bishoplastname = random.choice(BISHOPISLASTNAME)
        BISHOPSPHONE = [1234567890, 2345678912, 3456789123, 4567891234, 5678912340]
        BishopsPhone = random.choice(BISHOPSPHONE)
        ADDRESSLINE1 = ["Newyork", "Missippi", "California", "Texas", "Florida", "Ohio"]
        addressline = random.choice(ADDRESSLINE1)
        ADDRESSLANE2 = ["Florida", "Alaska", "Hawaii", "Georgia", "Virginia"]
        Addresslane2 = random.choice(ADDRESSLANE2)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_name']").send_keys(businessname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_phone']").send_keys(businessPhone)
        self.chromedriver.find_element(By.XPATH, #"//div[@id='w-node-_8e1a8b80-c215-8509-c5ed-d14a4799046b-eb9cff9f']//div[3]//input[1]").send_keys(businessurl)
                                       "(//input[@id='business_url'])[1]").send_keys(businessurl)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='business_url'])[2]").send_keys(businessemail)
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='business_description']").send_keys("the business description")
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH,"(//textarea[@id='business_description'])[2]").send_keys(servicoffer)
        self.chromedriver.find_element(By.XPATH," //input[@id='business_addressLine1']").send_keys(addressline1)
        self.chromedriver.find_element(By.XPATH," //input[@id='business_addressLine2']").send_keys("Hyd")

        time.sleep(2)
        dropdownEle=self.chromedriver.find_element(By.XPATH,"//select[@id='business_state']")
        businessDroplen=self.chromedriver.find_elements(By.XPATH, "//select[@id='business_state']//option").__len__()
        state_index=random.randrange(1, businessDroplen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='business_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(2)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Chicago")
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(postalcode)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchName-2'])[1]").send_keys(churname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='churchPhone-2'])[1]").send_keys(Churchphone)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[1]").send_keys(Pastorname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[1]").send_keys(Pastorlastname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[1]").send_keys(Pastorphonenum)
        time.sleep(2)
        #self.chromedriver.execute_script("arguments[0].click();", option)
        juri_index = 2
        juridictionDropdown = self.chromedriver.find_element(By.XPATH, "//select[@id='field-3']")
        juridList = option = juridictionDropdown.find_elements(By.XPATH,
                                                               "//select[@id='field-3']/optgroup/option").__len__()
        print("Juridiction Length=" + str(juridList))
        juridictionDropdown.click()
        # juri_index = random.randrange(0,juridList)
        print("juri_index:", juri_index)
        option = juridictionDropdown.find_element(By.XPATH,
                                                  "//select[@id='field-3']/optgroup/option[{}]".format(juri_index))
        self.chromedriver.execute_script("arguments[0].click();", option)
        option.click()
        self.chromedriver.find_element(By.XPATH,"//select[@id='field-3']/optgroup/option[2]").click()
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopFirstName-2'])[1]").send_keys(bishopisfirstname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopLastName-2'])[1]").send_keys(Bishoplastname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopPhone-2'])[1]").send_keys(BishopsPhone)
        regObj = self.chromedriver.find_element(By.XPATH,"(//p[contains(text(),'Register')])[1]")

        if (regObj.is_enabled()):
            print(" is enabled ")
            # self.assertTrue("Buttion is enabled:", True)
        else:
            print(" is disabled")
            #self.assertFalse("Buttion is enabled:", False)

        self.chromedriver.find_element(By.XPATH,
                                       #"(//p[contains(text(),'Register')])[1]").click()
                                       "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
        self.chromedriver.find_element(By.XPATH,
                                       #"(//p[contains(text(),'Register')])[1]").click()
                                       "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
        time.sleep(10)
        #self.assertFalse("Buttion is disable:", False)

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
