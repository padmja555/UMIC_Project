import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class BR_Individual_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    #UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))
    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def Login_UMIC(self,EMAILADDRESS ,PASSWORD):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(EMAILADDRESS)
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(PASSWORD)
        time.sleep(2)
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

    def test_BRregistrationPage_Individual(self):
        #self.chromedriver.get(self.UMICURL)
        for i in range(2):
            self.BR_MemberArea()
            time.sleep(5)
            self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()
            print("self.UMICUR:" + self.UMICURL)
            self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
            PHONENUM =[1234567890,3451267890,1234567890,9876543210,2345678912]
            #Phonenum = random.choice(Phonenum)
            Phonenum = random.choice(PHONENUM)
            subTestName = "_" + "Phonenum"
            print("subTestName:" +  subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRregistrationPage_Individual" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
                    self.UMIC_Individual_RegistrationPage(Phonenum)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC ChurchRegistration Busimess Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def UMIC_Individual_RegistrationPage(self,Phonenum):
        #self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        FIRSTNAME =["Ostia", "Albano", "Porto", "Santa", "Palestrina", "Frascati"]
        firstname =random.choice(FIRSTNAME)
        MIDDLENAME =["Franklin", "Graham", "Laurence", "Tucker", "Terrell"]
        middlename = random.choice(MIDDLENAME)
        LASTNAME = ["bischof", "Evesque", "Yepiskopov","Byssop", "Lefwinus"]
        lastname = random.choice(LASTNAME)
        PHONENUM = [1234567890, 2345678912, 3456789123, 4567891234,5678912340]
        Phonenum = random.choice(PHONENUM)
        Job =["Software", "doctor", "Engineer", "contact"]
        job= random.choice(Job)
        CHURCHNAME = ["St.Pauls", "Christ Church", "John in the Wilderness", "Basilica of Bom Jesus"]
        Churchname = random.choice(CHURCHNAME)
        CHURCHPHONE = [1234567890, 9876543216, 2345678919, 4563216789, 2134567893]
        Churchphone = random.choice(CHURCHPHONE)
        PASTORFITSTNAME = ["PaulRama", "Alwinde", "TFredrickPaul", "AThomas"]
        Pastorname = random.choice(PASTORFITSTNAME)
        PASTORLASTNAME = ["Argentine", "PuertoRican", "heires", "Slovakia"]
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
        ADDRESSLANE1 = ["texas", "Newyork", "NewJesery", "New Mexico ", "florida"]
        Addresslane1 = random.choice(ADDRESSLANE1)
        ADDRESSLANE2 =("NewYork", "LosAngeles", "Chicago, Illinois", "Houston", "Phoenix")
        Addresslane2 = random.choice(ADDRESSLANE2)
        ZIPCODE =[21043,21042,21044, 21053, 21021]
        ZIpCode  = random.choice(ZIPCODE)
        self.chromedriver.find_element(By.XPATH,
                                       #"//div[normalize-space()='Individual']" ).click()
                                       "//a[@id='w-tabs-0-data-w-tab-3']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorFirstName']").send_keys(firstname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorMiddleName']").send_keys(middlename)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName']").send_keys(lastname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone']").send_keys(Phonenum)
        self.chromedriver.find_element(By.XPATH,"//input[@id='pastorPhone-3']").send_keys(job)
        self.chromedriver.find_element(By.XPATH,"//form[@id='pastorRegistration']//input[@id='addressLine']").send_keys(Addresslane1)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastor_city']").send_keys("Los Angeles")
        time.sleep(3)
        dropdownEle = self.chromedriver.find_element(By.XPATH, "//select[@id='pastor_state']")
        time.sleep(3)
        professionStateOptlen = dropdownEle.find_elements(By.XPATH, "//select[@id='pastor_state']/option").__len__()
        state_index = random.randrange(0, professionStateOptlen)
        print("stateindex:", state_index)
        option = dropdownEle.find_element(By.XPATH, "//select[@id='pastor_state']/option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH,
                                      "(//input[@id='zipcode-2'])[3]").send_keys(ZIpCode)

        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchName-2'])[3]").send_keys(Churchname)
        self.chromedriver.find_element(By.XPATH,"(//input[@id='churchPhone-2'])[3]").send_keys(Churchphone)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorFirstName-2'])[4]").send_keys(Pastorname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2'])[4]").send_keys(Pastorlastname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorPhone-2'])[4]").send_keys(Pastorphonenum)
        #self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-_70d8571d-a96f-26a8-b63f-b1161599a06b-eb9cff9f']//select[@id='field-3']")
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH,"//div[@id='w-node-_70d8571d-a96f-26a8-b63f-b1161599a06b-eb9cff9f']//select[@id='field-3']").send_keys("California Northern First")
                                       #"//select[@select='jurisdictions'])[4])").send_keys("Arzona Jurisdiction ")
        #"//select[@id='field-3']//optgroup/option[4]").send_keys("Alabama First Jurisdiction")

        time.sleep(2)
        '''
        juri_index = 2
        juridictionDropdown = self.chromedriver.find_element(By.XPATH, "//select[@id='field-3']")
        juridList = option = juridictionDropdown.find_elements(By.XPATH,
                                                               "//select[@id='field-3']/optgroup/option").__len__()
        print("Juridiction Length=" + str(juridList))
        juridictionDropdown.click()
        juri_index = random.randrange(0,juridList)
        print("juri_index:", juri_index)
        option = juridictionDropdown.find_element(By.XPATH,
                                                  "//select[@id='field-3']/optgroup/option[{}]".format(juri_index))
        option.click()
        

        juri_index = 2
        juridictionDropdown = self.chromedriver.find_element(By.XPATH, "(//select[@id='field-3'])[4]")
        juridList = option = juridictionDropdown.find_elements(By.XPATH,
                                                               "(//select[@id='field-3'])[4]/optgroup/option").__len__()
        print("Juridiction Length=" + str(juridList))
        juridictionDropdown.click()
        juri_index = random.randrange(1,14)
        #print("Juridiction Length=" + str(juridList))
        print("juri_index:", juri_index)
        option = juridictionDropdown.find_element(By.XPATH,
                                                  "(//select[@id='field-3'])[4]/optgroup/option[{}]".format(juri_index))
        option.click()
        '''
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopFirstName-2'])[3]").send_keys(bishopisfirstname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopMiddleName-2'])[3]").send_keys(bishopismiddlename)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopLastName-2'])[3]").send_keys(Bishoplastname)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='bishopPhone-2'])[3]").send_keys(BishopsPhone)
        time.sleep(2)

        regObj = self.chromedriver.find_element(By.XPATH,
                                                "//a[contains(@wized,'individual_submit')]//p[contains(text(),'Register')]")
        if (regObj.is_enabled()):
            print(" is enabled ")
            # self.assertTrue("Buttion is enabled:", True)
        else:
            print(" is disabled")
            #self.assertFalse("Buttion is enabled:", False)

        self.chromedriver.find_element(By.XPATH,"//a[contains(@wized,'individual_submit')]//p[contains(text(),'Register')]").click()

        time.sleep(3)
        #self.assertTrue("Buttion is enabled:", True)

        indidualEle = self.chromedriver.find_element(By.XPATH,"//h1[@wized='mylistings']")

                                                     #"//h1[@class='heading-style-h2']")
        # print("\n churEle Value:" )
        print("indidualEle Value:" + str(indidualEle))
        if (indidualEle.text == "My Listings"):
            print("Register your business professional test passed ")
            self.assertTrue("Business name is  created", True)
        else:
            print('Register your Business professional test failed ')
            self.assertFalse("Business name is than special characters.Please create defect in JIRA", False)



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
