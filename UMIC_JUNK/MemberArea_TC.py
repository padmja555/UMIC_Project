import itertools
import random
import time
from telnetlib import EC
from selenium.webdriver.support import expected_conditions as EC, wait
import requests
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from selenium.webdriver.remote.webelement import WebElement
from selenium.common import NoSuchElementException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename


class MemberArea_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Rama"
    CANCELTEXTNAME = "I am testing text  cancel button is working or not"
    PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGELOGINURL"))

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

    #@unittest.skipIf(cfg.get("env") == "DEV or PROD", "Skip DEV or PROD env")
    def test_UMIC_MYAccountpagelisting_Information(self):
    #def UMIC_MyAccountpaggeListing_Information(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(2)
        #self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        self.chromedriver.find_element(By.XPATH,"//a[@class='nav_link w-nav-link w--current']").click()
                                       #"//a[normalize-space()='My Account']").click()
        time.sleep(3)
        listingEle = self.chromedriver.find_element(By.XPATH,
                                                    "//h1[@id='w-node-_37dc78f0-c359-6172-1f70-eef7328f3a57-1269ff9a']")
        print("listing of element:", listingEle)
        if (listingEle == "Welcome back! Member's Area"):
            print("Member's Area ")
        else:
            print(" not Member's Area ")
                                       #"//*[@id='w-dropdown-list-0']/a[1]").click()
    def test_UMIC_MYAccountPage1(self):
        self.UMIC_MYAccountpage()
        # self.MYAccountpagelisting_Information()
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName1 = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            # print("url:" + url)
            urlName = sanitize_filename(urlName1)
            print("urlName:", urlName)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            if ("@" not in urlName or "@" not in url):
                with self.subTest(subTestName, mylink=mylink):
                    screenShotName = self._testMethodName + subTestName.strip()
                    screenShotName = self.SCREENSHOT_PATH + screenShotName.rstrip() + '.png'
                    self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                    # print("screenShotName:", screenShotName)
                    response = requests.get(url)
                    if response.status_code == 200:
                        self.assertTrue(subTestName, True)
                        # print(subTestName + " testing SUCCESSFUL")
                    else:
                        errorMsg = "UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                        self.assertFalse(errorMsg, False)
                        # print(subTestName + " testing FAILED")
    def UMIC_MyListingPage(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(5)
        #self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()
    def test_UMIC_MYAccountpage_Logout(self):
        self.UMIC_MYAccountpage()
        time.sleep(8)
        self.chromedriver.find_element(By.XPATH, "/html/body/div/div[2]/div[1]/div/div/nav/div").click()
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//a[normalize-space()='Log Out']").click()


    @unittest.skipIf(cfg.get("env") == "DEV or PROD", "Skip DEV or PROD env")
    def test_UMIC_AccountListing_Business_ListingsPage(self):
        self.UMIC_MyListingPage()
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Business']").click()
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

    def test_UMICAccounting_Churches_ListingsPage(self):
        self.UMIC_MyListingPage()
        #self.UMIC_MYAccountpage()
        time.sleep(5)
        # self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH,
                                       "//div[normalize-space()='Church']").click()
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

    def test_UMICAccounting_Paster_ListingsPage(self):
        self.UMIC_MyListingPage()
        # self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Pastor']").click()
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

    def test_UMICAccounting_Profession_ListingsPage(self):
        self.UMIC_MyListingPage()
        # self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Profession']").click()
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

    def test_UMICAccounting_MyListingsstatus(self):
        self.UMIC_MyListingPage()
        time.sleep(4)
        self.chromedriver.find_element(By.ID, "Status-2").click()
        Element = (self.chromedriver.find_element(By.ID, "Status-2"))
        drp = Select(Element)
        # count the niumber of option status
        print("list of status:", len(drp.options))
        statusOptionIndex = random.randrange(len(drp.options))
        print("selection option:", statusOptionIndex)
        myOption = drp.select_by_index(statusOptionIndex)
        time.sleep(5)

    def test_UMICAccounting_BusinesssearchLisiting(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Business']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "Status-2").click()
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))

        for i in range(10):
            optIndex = random.randrange(0, len(elementOptlist))
            for ele in elementOptlist:
                print("ele.Text:", ele.text)
                print("ele.innerHtml:", ele.get_attribute("innerHTML"))
            print("My list option:", elementOptlist[optIndex].text)
            time.sleep(1)
            statusOption = WebDriverWait(self.chromedriver, 10). \
                until(EC.visibility_of_element_located((By.ID, "Status-2")))
            ActionChains(self.chromedriver).move_to_element(statusOption).send_keys( elementOptlist[optIndex].text).click().perform()
            time.sleep(1)
            try:
                self.chromedriver.find_element(By.ID, "name").clear()
                self.chromedriver.find_element(By.ID, "name").send_keys("Srasys")
                self.chromedriver.find_element(By.ID, "name")
                # create alert object
                eleSear = self.chromedriver.find_element(By.XPATH,
                                                         # "//p[@class='listings_search-results']//span[@wized='myfilteredbusinesses_count']")
                                                         "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
                print("text:", eleSear.text)
                if (eleSear.text.find("results matching your search") >= 0):
                    print("results matching your search to passed")
                    sucessCount = +1
                    # self.assertTrue("results matching your search", True)
                    # return
            except NoSuchElementException:
                print("NoSuchElementExeption No Results found")
                pass
                time.sleep(2)
                print("sucessCount:", sucessCount)
                if (sucessCount == elementOptlist):
                    self.assertTrue("results matching your search", True)
                else:
                    self.assertFalse("results matching your search", False)

    def test_UMICAccounting_ChruchsearchLisiting(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Church']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "Status-2").click()
        Element = (self.chromedriver.find_element(By.ID, "Status-2"))
        drp = Select(Element)
        optionLen = len(drp.options)
        # count the niumber of option status
        print("list of status:", optionLen)
        sucessCount = 0
        for i in range(optionLen):
            print("total optional:", i)
            statusOptionIndex = random.randrange(optionLen)
            print("selection option:", statusOptionIndex)
            myOption = drp.select_by_index(statusOptionIndex)
            time.sleep(7)
            self.chromedriver.find_element(By.ID, "Status-2").send_keys(Keys.TAB)

            # self.chromedriver.find_element(By.ID, "Status-2").click()
            try:
                self.chromedriver.find_element(By.ID, "name").clear()
                self.chromedriver.find_element(By.ID, "name").send_keys("hyderabad chruch")
                self.chromedriver.find_element(By.ID, "name").send_keys(Keys.ENTER)
                eleSear = self.chromedriver.find_element(By.XPATH,
                                                         # "//p[@class='listings_search-results']//span[@wized='myfilteredbusinesses_count']")
                                                         "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
                print("text:", eleSear.text)
                if (eleSear.text.find("results matching your search") >= 0):
                    print("results matching your search to passed")
                    sucessCount = +1
                    # self.assertTrue("results matching your search", True)
                    # return
            except NoSuchElementException:
                print("NoSuchElementExeption No Results found")
                pass
            time.sleep(2)
        print("sucessCount:", sucessCount)
        if (sucessCount == optionLen):
            self.assertTrue("results matching your search", True)
        else:
            self.assertFalse("results matching your search", False)

    def test_UMICAccounting_PastorsearchLisiting(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Pastor']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "name").send_keys("Chenna")

    def test_UMICAccounting_ProfessionsearchLisiting(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Profession']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(5)
        self.chromedriver.find_element(By.ID, "name").send_keys("Working")


    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        # self.chromedriver.close()
        # self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
