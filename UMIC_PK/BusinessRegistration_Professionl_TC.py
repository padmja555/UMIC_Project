import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class BR_Profession_TC(unittest.TestCase):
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
        time.sleep(2)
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

    def test_BRegistration_Profession(self):
        #self.chromedriver.get(self.UMICURL)
        for i in range(2):
            self.BR_MemberArea()
            #self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()
            print("self.UMICUR:" + self.UMICURL)
            self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()
            time.sleep(5)
            PROFESSION = ["Software", "Pastor", "Teacher", "Doctor", "Business"]
            profession = random.choice(PROFESSION) + '--' + str(random.randrange(1, 100))
            subTestName = "_" + profession
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Profession" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
                    self.Business_ProfessionRegistrationPage(profession)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC BusinessRegistration Professions Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def Business_ProfessionRegistrationPage(self, profession):
        #self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        FIRSTNAME =["Ostia", "Albano", "Porto", "Santa", "Palestrina", "Frascati"]
        firstname =random.choice(FIRSTNAME)
        LASTNAME = ["bischof", "Evesque", "Yepiskopov","Byssop", "Lefwinus"]
        lastname = random.choice(LASTNAME)
        DESCRIPTION = ["What years of reports on the health benefits of moderate drinking have" \
                       "done is to drown the123fundamental understanding890 that less harm" \
                       "harmless, saysDr Pankaj Chaturvedi, Deputy Director, Centre",

                       "He declared that efforts to weaken the party would not succeed as scores of workers are ready for any of" \
                       "sacrifice. The BRS party, after removing the Telangana word from its nomenclature, has become an abode" \
                       "for anti-Telangana forces like the MIM which had"
                       ]
        description = random.choice(DESCRIPTION)
        CHURCHNAME = ["Shimla Christ Church", "Basilica of BomJesus", "All Saints Church",
                      "Santa Cruz Basilica"]
        churchname = random.choice(CHURCHNAME)
        CHURCHPHONE = [1234567890, 9876543210, 2345678919, 4563216789, 2134567893]
        Churchphone = random.choice(CHURCHPHONE)
        PASTORFITSTNAME = ["PaulRamankutty", "Vincent", "TFredrickPaul", "AThomas"]
        Pastorname = random.choice(PASTORFITSTNAME)
        # PASTORMIDDLENAME =["Ramankutt", "Alwin", "Fredrick", "Tho12mas", "Jacob ", "Samue"]
        # Pastormiddlename = random.choice(PASTORMIDDLENAME)
        PASTORLASTNAME = ["Argentine", "PuertoRican", "heires", "Argentine", "Slovakia"]
        Pastorlastname = random.choice(PASTORLASTNAME)
        PASTORPHONENUM = [1234567891, 9876543213, 1234567890, 2345678912, 2345678912]
        PASTORPHONENUM = [1234567891, 9876543213, 1234567890, 2345678912, 2345678912]
        Pastorphonenum = random.choice(PASTORPHONENUM)
        BISHOPISFIRSTNAME = ["Ostia", "Albano", "Porto", "Santa", "Palestrina", "Frascati"]
        bishopisfirstname = random.choice(BISHOPISFIRSTNAME)
        BISHOPISLASTNAME = ["bischof", "Evesque", "Yepiskopov", "Byssop", "Lefwinus"]
        Bishoplastname = random.choice(BISHOPISLASTNAME)
        BISHOPSPHONE = [1234567890, 2345678912, 3456789123, 4567891234, 5678912344]
        BishopsPhone = random.choice(BISHOPSPHONE)
        ADDRESSLINE1 = ["Newyork", "Missippi", "California", "Texas", "Florida", "Ohio"]
        addressline = random.choice(ADDRESSLINE1)
        ADDRESSLANE2 = ["Florida", "Alaska", "Hawaii", "Georgia", "Virginia"]
        Addresslane2 = random.choice(ADDRESSLANE2)
        POSTALCODE = [50034, 50023, 50012, 50056, 50067]
        Postalcode = random.choice(POSTALCODE)
        time.sleep(2)

        self.chromedriver.find_element(By.XPATH,
                                       #"//div[normalize-space()='Profession']").click()
                                       "//a[@id='w-tabs-0-data-w-tab-2']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorFirstName-3']").send_keys(firstname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName-3']").send_keys(lastname)

        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").send_keys(profession)
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='field-2']").send_keys(description)
        self.chromedriver.find_element(By.XPATH," (//input[@id='addressLine'])[2]").send_keys(addressline)
        self.chromedriver.find_element(By.XPATH, " (//input[@id='addressLine-2'])[2]").send_keys(Addresslane2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='profession_city']").send_keys("Los Angeles")
        time.sleep(3)
        dropdownEle = self.chromedriver.find_element(By.XPATH, "//select[@id='profession_state']")
        time.sleep(3)
        professionStateOptlen = dropdownEle.find_elements(By.XPATH, "//select[@id='profession_state']/option").__len__()
        state_index = random.randrange(0, professionStateOptlen)
        print("stateindex:", state_index)
        option = dropdownEle.find_element(By.XPATH, "//select[@id='profession_state']/option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(1)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH, "(//input[@id='zipcode-2'])[2]").send_keys(Postalcode)
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='churchName-2'])[2]").send_keys(churchname)
        self.chromedriver.find_element(By.XPATH,
                                        "(//input[@id='churchPhone-2'])[2]").send_keys(Churchphone)
        self.chromedriver.find_element(By.XPATH,
                                       "(//input[@id='pastorFirstName-2'])[3]").send_keys(Pastorname)
        self.chromedriver.find_element(By.XPATH,
                                       "(//input[@id='pastorLastName-2'])[3]").send_keys( Pastorlastname)
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='pastorPhone-2'])[3]").send_keys(Pastorphonenum)
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-a56d597f-6cf4-c6ef-581c-55043c17f20d-eb9cff9f']//select[@id='field-3']").send_keys("California West Coas")
                                       #"(//select[@id='field-3'])[3]").send_keys("Arzona Jurisdiction ")

        time.sleep(3)
        '''
        juri_index = 2
        juridictionDropdown = self.chromedriver.find_element(By.XPATH, "(//select[@id='field-3'])[3]")
        juridList = option = juridictionDropdown.find_elements(By.XPATH,
                                                               "(//select[@id='field-3'])[3]/optgroup/option").__len__()
        self.chromedriver.execute_script("arguments[0].click();",  option)
        print("Juridiction Length=" + str(juridList))
        time.sleep(5)
        juridictionDropdown.click()
        juri_index = random.randrange(1,14)
        #print("Juridiction Length=" + str(juridList))
        print("juri_index:", juri_index)
        option = juridictionDropdown.find_element(By.XPATH,
                                                  "(//select[@id='field-3'])[3]/optgroup/option[{}]".format(juri_index))
        option.click()
        '''
        time.sleep(1)

        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='bishopFirstName-2'])[2]").send_keys( bishopisfirstname)
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='bishopLastName-2'])[2]").send_keys(Bishoplastname)
        self.chromedriver.find_element(By.XPATH,
                                       " (//input[@id='bishopPhone-2'])[2]").send_keys(BishopsPhone)
        print("Postalcode:", str(Postalcode))
        time.sleep(2)
        regObj = self.chromedriver.find_element(By.XPATH,
                                               "//a[@wized='profession_submit']//p[contains(text(),'Register')]")

        if (regObj.is_enabled()):
            print(" is enabled ")
            # self.assertTrue("Buttion is enabled:", True)
        else:
            print(" is disabled")
            #self.assertFalse("Buttion is enabled:", False)

        self.chromedriver.find_element(By.XPATH,
                                                "//a[@wized='profession_submit']//p[contains(text(),'Register')]").click()

        time.sleep(1)

        professionEle = self.chromedriver.find_element(By.XPATH, "//h1[@wized='mylistings']")
        # print("\n professionEle Value:" )
        print("professionEle Value:" + str(professionEle))
        if (professionEle.text == "Register your businessProfession"):
            print("Register your business test passed ")
            self.assertFalse("Business name is  created", False)
        else:
            print('Register your Business test failed ')
            self.assertTrue("Business name is than special characters.Please create defect in JIRA", True)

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
