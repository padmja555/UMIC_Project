import random
import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class BR_Pastor_TC(unittest.TestCase):
    SCREENSHOT_PATH = 'Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))


    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_BRegistration_Pastor(self):
        for i in range(10):
            PHONENUM = [1234567898, 2345678910,5678912340,6789123409,45678901234,67890123456]
            Phonenum= random.choice(PHONENUM)
            subTestName = "_" + str(Phonenum)
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = "test_BRegistration_Pastor" + subTestName + ".png"
                print("screenShotName:", screenShotName)
                try:
                    self.UMICBusiness_PastorRegistrationPage(Phonenum)
                except:
                    self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)
                    self.assertFalse("Failed to  in  test UMIC BusinessRegistration Pastor Link  ", True)
                self.chromedriver.get_screenshot_as_file(self.SCREENSHOT_PATH + screenShotName)

    def UMICBusiness_PastorRegistrationPage(self, Phonenum):
        print("This is pastor page:", self.UMICURL)
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        PASTORFITSTNAME=[" PaulRamankutty", " AlwindeAlwis", "TFredrickPaul@", "AThomas"]
        Pastorname = random.choice(PASTORFITSTNAME)
        PASTORMIDDLENAME =["Ramankutt", "Alwin", "Fredrick", "Tho12mas", "Jacob ", "Samue"]
        Pastormiddlename = random.choice(PASTORMIDDLENAME)
        PASTORLASTNAME = [" Argentine", "PuertoRican", "heires", "Argentine", "Slovakia"]
        Pastorlastname=random.choice(PASTORLASTNAME)
        PASTORPHONENUM= [1234567891, 9876543213, 12345678901, 2345678912, 2345678912]
        Pastorphonenum =random.choice(PASTORPHONENUM)
        ADDRESSLINE1 = ["Newyork", "Missippi", "California", "Texas", "Florida", "Ohio"]
        addressline = random.choice(ADDRESSLINE1)
        ADDRESSLANE2 = ["Florida", "Alaska", "Hawaii", "Georgia", "Virginia"]
        Addresslane2 = random.choice(ADDRESSLANE2)
        POSTALCODE = [50034, 50023, 50012,50056,50067]
        Postalcode = random.choice(POSTALCODE)

        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        time.sleep(5)
        self.chromedriver.find_element(By.NAME, "pastorFirstName").send_keys(Pastorname)
        self.chromedriver.find_element(By.NAME, "pastorMiddleName").send_keys(Pastormiddlename)
        time.sleep(5)
        self.chromedriver.find_element(By.NAME, "pastorLastName").send_keys(Pastorlastname)
        self.chromedriver.find_element(By.ID, "pastorPhone").send_keys(Pastorphonenum)
        self.chromedriver.find_element(By.XPATH, "//form[@id='pastorRegistration']//input[@id='addressLine']").send_keys(addressline)
                                       #"//input[@id='addressLine']").send_keys("Hyderabad")
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//form[@id='pastorRegistration']//input[@id='addressLine-2']").send_keys(Addresslane2)
        self.chromedriver.find_element(By.XPATH,"//input[@id='pastor_city']").send_keys("Los Angeles")

                                       #"//input[@id='addressLine-2']").send_keys("ghjuytrd")
        time.sleep(4)
        dropdownEle=self.chromedriver.find_element(By.XPATH, "//select[@id='pastor_state']")
        time.sleep(3)
        pastorStateOptlen=dropdownEle.find_elements(By.XPATH,"//select[@id='pastor_state']/option").__len__()
        state_index=random.randrange(0,pastorStateOptlen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='pastor_state']/option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='zipcode-2'])[2]").send_keys(Postalcode)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@wized='pastor_submit']").click()
        time.sleep(5)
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
