import itertools
import time
import requests
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class UMICContactPageTest(unittest.TestCase):
    SCREENSHOT_PATH = './../Reports/images/'
    #UMICHOMEPAGE = "https://umic-56d5b6.webflow.io/contact-us"
    FIRSTNAME = "Padmavathi"
    LASTNAME = "ABC"
    EMAILADDRESS = "abc123@gmail.com"
    PHONENUM = "12345678"
    YOURMESSAGE = "For example in case of Gmail FRS consists details like for login whatfields should be present and what are valid inputs. This means FRS will" \
                  "have screen level details of the application"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("CONTACTURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def UMIC_ContactPage_Information(self):
        if (cfg.get("env") == "TEST"):
            self.chromedriver.find_element(By.NAME, "Name").send_keys(self.FIRSTNAME +  ' ' + self.LASTNAME)
        else:
            self.chromedriver.find_element(By.ID, "First-Name").send_keys(self.FIRSTNAME)
            self.chromedriver.find_element(By.ID, "Last-Name").send_keys(self.LASTNAME)
        if (cfg.get("env") == "TEST"):
            self.chromedriver.find_element(By.NAME, "Email").send_keys(self.EMAILADDRESS)
        else:
            self.chromedriver.find_element(By.ID, "email").send_keys(self.EMAILADDRESS)
        self.chromedriver.find_element(By.ID, "Phone").send_keys(self.PHONENUM)
        self.chromedriver.find_element(By.XPATH,"//*[@id='field' or@id='Message']").send_keys(self.YOURMESSAGE)
        #self.chromedriver.find_element(By.XPATH, "//textarea[@id='field']").send_keys(self.YOURMESSAGE)
        if (cfg.get("env") == "TEST"):
            self.chromedriver.find_element(By.XPATH, "//p[normalize-space()='Submit']").click()
        else:
            self.chromedriver.find_element(By.XPATH, "//input[@value='Submit']").click()

    def test_UMIC_ContactPage(self):
        self.chromedriver.get(self.UMICURL)
        self.UMIC_ContactPage_Information()

    def test_UMIC_ContactPage_subLinks(self):
        self.chromedriver.get(self.UMICURL)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))

        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            #print("url:", url)
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            #print("urlname:" + urlName)
            if ("@" not in urlName or "@" not in url):
                subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
                #subTestName = "_test_UrlName:" + urlName + "_URL:" + url
                with self.subTest(subTestName, mylink=mylink):
                    screenShotName = self._testMethodName + subTestName.strip()
                    screenShotName = self.SCREENSHOT_PATH + screenShotName.rstrip() + '.png'
                    self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                    response = requests.get(url)
                    if (response.status_code != 200):
                        errorMsg = "UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                        self.assertFalse(errorMsg, False)
                        # print(subTestName + " testing FAILED")
                    else:
                        self.assertTrue(subTestName, True)
                        # print(subTestName + " testing SUCCESSFUL")
            else:
                print("@ not found in the text")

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
