import time

import requests
from selenium.webdriver.common.by import By
import unittest
from Config.UMICConfig import env_Config as cfg
from Utils.CommonDriver import CommonDriver
from pathvalidate import sanitize_filename

from Utils.CommonUtils import CommonUtils


class BR_Sub_links_TC1(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Rama"
    CANCELTEXTNAME = "I am testing text  cancel button is working or not"
    PASSWORD = "Sambrajyam$123"
    #UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSREGISTRATIONURL"))


    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()
    def UMIC_MYAccountpage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@id='email']").send_keys(self.EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys(self.PASSWORD)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,
                                       "/html/body/div/main/section/div/div/div/div/div[2]/div/form/a/p").click()
        time.sleep(2)



    def test_BRSublinks_TC(self):
        self.chromedriver.get(self.UMICURL)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()) )

        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            # print("url:", url)
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            subTestName = str(myCount) + "_" + urlName
            print("subTestName:", subTestName)
            with self.subTest(subTestName, mylink=mylink):
                print("subTestName:", subTestName)
                # changed the following line and included self._testMethodName to fix padma problem
                screenShotName = self.SCREENSHOT_PATH + self._testMethodName + subTestName.rstrip() + '.png'
                self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                if (CommonUtils.checkSpecialCharcter(url)):
                    self.assertTrue(subTestName, True)
                else:
                    response = requests.get(url)
                    if response.status_code == 200:
                        self.assertTrue(subTestName, True)
                    else:
                        errorMsg = "UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                        self.assertFalse(errorMsg, False)
                        # print(subTestName + " testing FAILED")
            print("done with sub test")

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        self.chromedriver.close()
        self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)

