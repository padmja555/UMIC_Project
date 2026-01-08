import random
import time
import requests
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
import unittest
from selenium.webdriver.remote.webelement import WebElement
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class UMICBRegistrationPageTC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))
    DESCRIPTION1="Python Assignment decscription details"
    DESCRIPTION2="Python Assignment 123456789-I, Python Assignment 123456789-II, Python Assignment 123456789-III" \
             " , Python Assignment 123456789-IV, Python Assignment 123456789-V, Python Assignment 123456789-VI" \
             ", Python Assignment 123456789-VII, Python Assignment 123456789-VIII, Python Assignment 123456789-IX, Python Assignment 123456789-X" \
             ", Python Assignment 123456789-XI "
    DESCRIPTION3 = "A.srs describes what client is expecting from the system. For example in case of Gmail" \
                   "SRS consists details like first page should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the functionality in SRS will be written down in more technical terms" \
                   "For example in case of Gmail FRS consists details like for login whatfields should be present and what are valid inputs. This means FRS will" \
                   "have screen level details of the applicationA.srs describes what client is expecting from the system." \
                   "For example in case of Gmail SRS consists details like first page " \
                   "should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the " \
                   "functionality in SRS will be written down in more technical terms." \
                   "For example in case of Gmail FRS consists details like for login what " \
                   "fields should be present and what are valid inputs. This means FRS will" \
                   "have screen level details of the applicationA.srs describes what client" \
                   "is expecting from the system. For example in case of Gmail SRS consists " \
                   "details like first page should be login, to access mail box user should" \
                   "be authenticated. FRS describes how above requirements will be developed .in FRS, the functionality in SRS will be written " \
                   "down in more technical terms. For example in case of Gmail FRS consists details like for login what fields should be " \
                   "present and what are valid inputs. This means FRS will have screen level details of the application" \
                   "A.srs describes what client is expecting from the system." \
                   "For example in case of Gmail SRS consists details like first page" \
                   "should be login, to access mail box user should be authenticated." \
                   "FRS describes how above requirements will be developed .in FRS, the" \
                   "functionality in SRS will be written down in more technical terms." \
                   "For example in case of Gmail FRS consists details like for login what" \
                   "fields should be present and what are valid inputs. This means FRS will" \

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_UMIC_BusinessMainLinks(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
    def test_UMICBusiness_RegistrationPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//input[@id='businessName']").send_keys("Marchme nbtb")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='businessPhone'])[1]").send_keys(1234567891)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,"//input[@id='businessURL']").send_keys("WWW.google.com")
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='businessDescription']").send_keys("the hindu news paper ")
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,
                                       #"//input[@id='addressLine''] ").send_keys("Addresslane")
                                    "//form[@id='businessRegistration']//div//input[@id='addressLine']").send_keys("Hyderabad")
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").click()

        self.chromedriver.find_element(By.XPATH, "//input[@id='business_city']").send_keys("Chicago")
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='business_zip']").send_keys(50036)
                                       #"//input[@id='zipcode']").send_keys(50003)
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH, "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
        self.chromedriver.find_element(By.XPATH, "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()
        self.chromedriver.find_element(By.XPATH, "//a[@wized='business_submit']//p[contains(text(),'Register')]").click()

        #self.chromedriver.find_element(By.LINK_TEXT, "Register").click()
        self.chromedriver.find_element(By.XPATH, "//a[contains(@wized,'business_submit')]").click()
    def test_UMICBusiness_ChurchRegistrationPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()

        self.chromedriver.find_element(By.NAME, "bishopFirstName").send_keys("working")
        self.chromedriver.find_element(By.NAME, "bishopMiddleName").send_keys("kolla")
        self.chromedriver.find_element(By.NAME, "bishopLastName").send_keys("vathi")
        self.chromedriver.find_element(By.XPATH, "//input[@id='bishopPhone']").send_keys(9441882188)
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorMiddleName-2'])").send_keys("peter")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorMiddleName-2'])[1]").send_keys("sam")
        self.chromedriver.find_element(By.XPATH, "(//input[@id='pastorLastName-2])[2]").send_keys("petrtr")
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='pastorPhone-2']").send_keys(1234567890)
        self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div[@class='form_address-wrapper']//input[@id='addressLine']").send_keys("Bangolre")
        self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div[@class='form_address-wrapper']//input[@id='addressLine-2']").send_keys("Hyderabad")

        #self.chromedriver.find_element(By.ID, "churchName").send_keys("Hyderbad church")
        s#elf.chromedriver.find_element(By.ID, "churchPhone").send_keys("1234567899")

        self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div[@class='form_address-wrapper']//input[@id='addressLine']").send_keys("	Jackson")
        self.chromedriver.find_element(By.XPATH, "//div[@class='form_grid']//div[@class='form_address-wrapper']//input[@id='addressLine-2']").send_keys("Vicksburg")
        self.chromedriver.find_element(By.XPATH, "//input[@id='church_city']").send_keys("Los Angeles")
        time.sleep(3)
        dropdownEle=self.chromedriver.find_element(By.XPATH, "//select[@id='church_state']")
        time.sleep(5)
        churchStateOptlen=dropdownEle.find_elements(By.XPATH,"//select[@id='church_state']//option").__len__()
        state_index=random.randrange(0,churchStateOptlen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='church_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,"//input[@id='zipcode-2']").send_keys(39212)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,"//a[@wized='church_submit']//p[contains(text(),'Register')]").click()

    def test_UMICBusiness_PastorRegistrationPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()

        self.chromedriver.find_element(By.NAME, "pastorFirstName").send_keys("petor")
        self.chromedriver.find_element(By.NAME, "pastorMiddleName").send_keys("Faster")
        time.sleep(5)
        self.chromedriver.find_element(By.NAME, "pastorLastName").send_keys("junna")
        self.chromedriver.find_element(By.ID, "pastorPhone").send_keys("9441882166")
        self.chromedriver.find_element(By.XPATH, "//form[@id='pastorRegistration']//input[@id='addressLine']").send_keys("hyderabad")
                                       #"//input[@id='addressLine']").send_keys("Hyderabad")
        time.sleep(4)
        self.chromedriver.find_element(By.XPATH, "//form[@id='pastorRegistration']//input[@id='addressLine-2']").send_keys("vijyawadew")
                                       #"//input[@id='addressLine-2']").send_keys("ghjuytrd")
        #self.chromedriver.find_element(By.XPATH, "//input[@id='church_city']").send_keys("Los Angeles")
        time.sleep(3)
        dropdownEle=self.chromedriver.find_element(By.XPATH, "//select[@id='pastor_state']")
        time.sleep(3)
        churchStateOptlen=dropdownEle.find_elements(By.XPATH,"//select[@id='pastor_state']//option").__len__()
        state_index=random.randrange(0,churchStateOptlen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='pastor_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()

        self.chromedriver.find_element(By.XPATH, "//input[@id='pastor_city").click()

        self.chromedriver.find_element(By.XPATH,"//a[contains(@wized,'pastor_submit')]//p[contains(text(),'Register')]").click()
                                       #"//a[@wized='pastor_submit']").click()

    def test_UMICBusiness_ProfessionRegistrationPage(self):
        time.sleep(4)
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        self.chromedriver.find_element(By.XPATH, "//input[@id='professionName-2']").send_keys("working")
        self.chromedriver.find_element(By.XPATH, "//textarea[@id='field-2']").send_keys("Content Moderation Services")
        '''
        "Get Expert Advice and Curated Content on Searchley. Explore the Best Info the hindupapaer of the elements of"\  
        "NowUseful & Relevant. Find All Info You Want. Find in Seconds Quick Answers. 100+ Unique Results")
        '''
        self.chromedriver.find_element(By.XPATH, "//form[@id='professionRegistration']//input[@id='addressLine']").send_keys("New York")
        self.chromedriver.find_element(By.XPATH,"//form[@id='professionRegistration']//input[@id='addressLine-2']").send_keys("Newark-Jersey")
        #self.chromedriver.find_element(By.XPATH, "//input[@id='church_city']").send_keys("Los Angeles")
        time.sleep(3)
        dropdownEle=self.chromedriver.find_element(By.XPATH, "//select[@id='profession_state']")
        time.sleep(5)
        churchStateOptlen=dropdownEle.find_elements(By.XPATH,"//select[@id='profession_state']//option").__len__()
        state_index=random.randrange(0,churchStateOptlen)
        print("stateindex:", state_index)
        option=dropdownEle.find_element(By.XPATH, "//select[@id='profession_state']//option[{}]".format(state_index))
        print("Total option list.text:", option.text)
        time.sleep(3)
        if (option is not None):
            option.click()

        self.chromedriver.find_element(By.XPATH, "//*[@id='wf-form-professionRegistration']/a").click()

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
