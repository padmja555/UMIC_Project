import time
import requests
from selenium.webdriver.common.by import By
import unittest
from selenium.webdriver.remote.webelement import WebElement
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class UMICBusinessListingsPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSLISTINGURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def setUp(self):
        print("inside setup method")

    def test_UMIC_BusinessMainLinks(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Professionals']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Businesses']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Churches']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Pastors']").click()

    @unittest.skipIf(cfg.get("env") == "PROD", "Skip PROD env")
    def test_UMICBusiness_Professional_ListingsPage(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Professionals']").click()
        hyperLinkList: list[WebElement] = self.chromedriver.find_elements(By.XPATH, '//a[@href]')
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            print("url:", url)
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            # subTestName = "_test_UrlName:" + urlName + "_URL:" + url
            if ("@" not in urlName or "@" not in url):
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

    @unittest.skipIf(cfg.get("env") == "PROD", "Skip PROD env")
    def test_UMICBusiness_Churches_ListingsPage(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Churches']").click()
        hyperLinkList: list[WebElement] = self.chromedriver.find_elements(By.XPATH, '//a[@href]')
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            print("url:", url)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            # subTestName = "_test_UrlName:" + urlName + "_URL:" + url
            if ("@" not in urlName or "@" not in url):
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
    @unittest.skipIf(cfg.get("env") == "PROD", "Skip PROD env")
    def test_UMICBusiness_Pastors_ListingsPage(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Churches']").click()
        hyperLinkList: list[WebElement] = self.chromedriver.find_elements(By.XPATH, '//a[@href]')
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            print("url:", url)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            # subTestName = "_test_UrlName:" + urlName + "_URL:" + url
            if ("@" not in urlName or "@" not in url):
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

    #@unittest.skipIf(cfg.get("env")=="PROD", "Skip PROD env")
    def test_UMICBusiness_SubBusinessListingsPage(self):
        print("csv.env:", cfg.get("env"))
        self.chromedriver.get(self.UMICURL)
        hyperLinkList: list[WebElement] = self.chromedriver.find_elements(By.XPATH, '//a[@href]')
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            print("url:", url)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            # subTestName = "_test_UrlName:" + urlName + "_URL:" + url
            if ("@" not in urlName or "@" not in url):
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
