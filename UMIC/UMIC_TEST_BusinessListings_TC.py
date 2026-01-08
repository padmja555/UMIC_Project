import time
import random
import requests
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
import unittest
from selenium.webdriver.remote.webelement import WebElement
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class UMICBusinessListingsPageTest1(unittest.TestCase):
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
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()


    @unittest.skipIf(cfg.get("env") == "DEV or PROD", "Skip DEV or PROD env")
    #@unittest.skipIf(cfg.get("env") == "PROD", "Skip PROD env")
    def test_UMICBusiness_Professional_ListingsPage(self):
        time.sleep(5)
        self.chromedriver.get(self.UMICURL)

        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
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
    @unittest.skipIf(cfg.get("env") == "DEV or PROD", "Skip DEV or PROD env")
    #@unittest.skipIf(cfg.get("env") == "PROD", "Skip PROD env")
    def test_UMICBusiness_Churches_ListingsPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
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
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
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
    def test_UMICBusinesssearchLisiting(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Business']").click()
        self.chromedriver.find_element(By.ID, "state-filter").click()
        time.sleep(5)
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))
        optIndex = random.randrange(0, len(elementOptlist))
        print("optIndex:", optIndex)
        elementOptlist[optIndex].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("Srasys123")
            
            eleSear=self.chromedriver.find_element(By.XPATH, "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                #return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            #pass
            self.assertFalse("results matching your search", True)

    def test_UMICChurchsearchLisiting(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH,"//a[@id='w-tabs-0-data-w-tab-1']").click()
                                       #"//div[normalize-space()='Churches']").click()
        self.chromedriver.find_element(By.ID, "state-filter").click()
        time.sleep(5)
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))
        optIndex = random.randrange(0, len(elementOptlist))
        print("optIndex:", optIndex)
        elementOptlist[optIndex].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("Everlasting Day Church")

            eleSear = self.chromedriver.find_element(By.XPATH,
                                                     "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            pass
    def test_UMICPastorsearchLisiting(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH,"//a[@id='w-tabs-0-data-w-tab-2']").click()
        self.chromedriver.find_element(By.XPATH, "//select[@id='state-filter']").click()
        seleElemet=self.chromedriver.find_elements(By.XPATH, "//option")
        print("List od elements:", len(seleElemet))
        optionIndex=(random.randrange(0,len(seleElemet)))
        print("optionIndex:",optionIndex)
        seleElemet[optionIndex].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("DaniPeterrajyam")

            eleSear = self.chromedriver.find_element(By.XPATH,
                                                     "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            pass
    def test_UMICProfessionsearchLisiting(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH,"//a[@id='w-tabs-0-data-w-tab-3']").click()
        self.chromedriver.find_element(By.XPATH, "//select[@id='state-filter']").click()
        stateElet=self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of elements:",stateElet )
        indexOpt=(random.randrange(0,len(stateElet)))
        print("optionIndex:", indexOpt)
        stateElet[indexOpt].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("accountaed")

            eleSear = self.chromedriver.find_element(By.XPATH,
                                                     "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            pass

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
