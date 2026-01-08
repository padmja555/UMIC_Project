import itertools
import time
import requests
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

from Utils.CommonUtils import CommonUtils


class FAQsPage_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    #UMICHOMEPAGE = "https://umic-56d5b6.webflow.io/faq"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("FAQPAGEURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_UMIC_FaqsPage_(self):
        self.chromedriver.get(self.UMICURL)
        hyperLinkList=self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        #print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()) )

        myCount=0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName=mylink.get_attribute("text")
            url=mylink.get_attribute("href")
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            subTestName = str(myCount) + "_" + urlName
            #subTestName = "_test_UrlName:" + urlName + "_URL:" + url
            with self.subTest(subTestName,mylink = mylink):
                print("subtest:", subTestName)
                print("mylink:", mylink)
                screenShotName = self._testMethodName + subTestName.strip()
                screenShotName = self.SCREENSHOT_PATH + screenShotName.rstrip() + '.png'
                self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                if( CommonUtils.checkSpecialCharcter(url)):
                    self.assertTrue(subTestName, True)
                else:
                    response = requests.get(url)
                    if (response.status_code != 200):
                        errorMsg="UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                        self.assertFalse(errorMsg, False)
                        print(subTestName + " testing FAILED")
                    else:
                        self.assertTrue(subTestName, True)
                        #print(subTestName + " testing SUCCESSFUL")

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName +  ",Name:" + self._testMethodName )
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-" )
        self.chromedriver.close()
        self.chromedriver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)