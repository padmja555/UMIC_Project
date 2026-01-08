import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
#BR_church_TC

class BR_Church_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    #UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))

    CHURCHNAME = "ReisMagosChurch"
    CHURCHPHONENUM=1234567891
    CHURCHWEBSITE = "www.yahoo#$%^&*!.com"
    CHURCHEMAIL = "ab123%^&***c@abc.com"
    PASTORNAME = "joshsmith"
    PASTORNUM = 7777777778
    JURISDICTION = "12345SDFH%^&*("
    PASTORFIRSTNAME = "sarmama"
    PASTORLASTNAME = "veev"
    BISHOPFIRSTNAME = "adithy"
    BISHOPLASTNAME = "satya"
    BISHOPPHONE = 2222222222
    ADDRESSLANE1 = "hyd"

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
        #self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()

    def test_BRregistrationPage_Church(self):
        self.BR_MemberArea()
        for i in range(5):
            #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
            print("self.UMICUR:" + self.UMICURL)
            self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Business Registration']").click()
            time.sleep(4)
            try:
                self.chromedriver.find_element(By.XPATH,  "//a[@id='w-tabs-0-data-w-tab-1']").click()
            except:
                print("Umic business church Registration")

            CHURCHNAME = ["Shimla ChristChurch", "Basilica of Bom Jesus", "All Saints Church",
                          "Santa Cruz Basilica", "hyd church", "StAnsChurch"]
            churchname = random.choice(CHURCHNAME) + '' + str(random.randrange(1, 100))
            CHURCHWEBSITE = ["www.flipcar.com", "www.amazon.com", "www.ennadu.com"]
            subTestName = "_" + "churchname"
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRregistrationPage_Church" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.UMIC_Church_RegistrationPage(churchname)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC ChurchRegistration Busimess Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                time.sleep(5)
    def UMIC_Church_RegistrationPage(self, churchname):
        CHURCHPHONE = [1234567890, 9876543210, 2345678919, 4563216678, 2134567893]
        Churchphone = random.choice(CHURCHPHONE)
        CHURCHWEBSITE = ["www.amazon.con", "https://in.churchofjesuschrist.org/",
                         "http://victorychurchesofindia.com/"]
        Churchwebsite = random.choice(CHURCHWEBSITE)
        CHURCHEMAIL = ["abc@abc.com", "divya@sdv.com", "jummulanare567@asd.com"]
        ChurchEmail = random.choice(CHURCHEMAIL)
        PASTORFITSTNAME = ["Paul", "Vincent", "TFredrickPaul", "AThomas"]
        Pastorname = random.choice(PASTORFITSTNAME)
        # PASTORMIDDLENAME =["Ramankutt", "Alwin", "Fredrick", "Tho12mas", "Jacob ", "Samue"]
        # Pastormiddlename = random.choice(PASTORMIDDLENAME)
        PASTORLASTNAME = ["Argentine", "PuertoRican", "heires", "Argentine", "Slovakia"]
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
        ZIPCODE = [21043, 21042, 21044, 21053, 21021]
        ZIpCode = random.choice(ZIPCODE)

        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchName']").send_keys(churchname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone']").send_keys(Churchphone)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-4']").send_keys(Churchwebsite)
        self.chromedriver.find_element(By.XPATH, "//input[@id='churchPhone-3']").send_keys(ChurchEmail)
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorFirstName-2']").send_keys(Pastorname)
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorLastName-2']").send_keys(Pastorlastname)
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//input[@id='pastorPhone-2']").send_keys(Pastorphonenum)
        #sself.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//select[@id='field-3']").send_keys("Maryland Central Juridicition")
        self.chromedriver.find_element(By.XPATH, "//div[@id='w-node-fe629bb3-9189-80cb-610b-0832a94b0e9c-eb9cff9f']//select[@id='field-3']").send_keys("Maryland Central Juridicition#")
        '''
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
        option.click()
        '''
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopFirstName']").send_keys(bishopisfirstname)
        self.chromedriver.find_element(By.NAME, "bishopMiddleName").send_keys(bishopismiddlename)
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopLastName']").send_keys(Bishoplastname)
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopPhone']").send_keys(BishopsPhone)

        self.chromedriver.find_element(By.XPATH, "(//input[@id='addressLine'])[1]").send_keys(
            addressline)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='addressLine-2'])[1]").send_keys(
            Addresslane2)
        # self.chromedriver.find_element(By.ID, "churchPhone").send_keys(Churchphone)
        self.chromedriver.find_element(By.XPATH, "//input[@id='church_city']").send_keys("New York")
        time.sleep(5)
        dropdownEle = self.chromedriver.find_element(By.XPATH, "//select[@id='church_state']")
        time.sleep(1)
        churchStateOptlen = dropdownEle.find_elements(By.XPATH, "//select[@id='church_state']//option").__len__()
        state_index = random.randrange(0, churchStateOptlen)
        print("stateindex:", state_index)
        option = dropdownEle.find_element(By.XPATH, "//select[@id='church_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()
        self.chromedriver.find_element(By.XPATH,
                                       "(//input[@data-name='Zipcode 2'])[1]").send_keys(ZIpCode)
        regObj = self.chromedriver.find_element(By.XPATH,"//p[contains(text(),'Register')]")

        if (regObj.is_enabled()):
            print(" is enabled ")
            #self.assertTrue("Buttion is enabled:", True)
        else:
            print(" is disabled")
            #self.assertFalse("Buttion is disbled:", False)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH,"//a[contains(@wized,'church_submit')]//p[contains(text(),'Register')]").click()
        self.chromedriver.find_element(By.XPATH,"//a[contains(@wized,'church_submit')]//p[contains(text(),'Register')]").click()

                                       #"(//p[contains(text(),'Register')])[2]").click()

        result=self.chromedriver.find_element(By.XPATH, "//h1[@wized='mylistings']")
        print("My Listingsresult:", result.text)
        time.sleep(3)

        if result.text == "My Listings":
                print("\n Inside else:" + result.text)
                self.assertTrue("Sucessfuly A churchof Application UMIC  ", True)
        else:
                print("\n Inside if:" + result.text)
                self.\
                    assertFalse("Sucessfuly A churchof Application UMIC  ", False)


        #self.assertFalse("Sucessfuly A churchof Application UMIC  ", False)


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
