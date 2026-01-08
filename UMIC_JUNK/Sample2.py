import itertools
import random
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC, wait
import requests
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from selenium.webdriver.remote.webelement import WebElement
from selenium.common import NoSuchElementException
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.select import Select
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename


class UMICMYAccountPage1Test(unittest.TestCase):
    SCREENSHOT_PATH = 'Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Rama"
    CANCELTEXTNAME = "I am testing text  cancel button is working or not"
    PASSWORD = "Sambrajyam$123"
    linksDict = {

        "Google": "https://google.com/",
        "CNN": "https://cnn.com"
    }  # create an empty dictionary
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

    def test_UMIC_MYAccountpagelisting_Information(self):
        # def UMIC_MYAccountpagelisting_Information(self):
        # self.chromedriver.get(self.UMICURL)
        self.UMIC_MYAccountpage()
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "/html/body/div/div[2]/div[1]/div/div/nav/div").click()
        self.chromedriver.find_element(By.XPATH, "//a[@class='nav_link w-nav-link w--current']").click()
        listingEle = self.chromedriver.find_element(By.XPATH, "//h1[normalize-space()='My Listings']")
        print("listing of element:", listingEle)
        if (listingEle == "My Listings"):
            print("mylisting page ")
        else:
            print(" not My listing ")
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "/html/body/div/div[2]/div[1]/div/div/nav/div/nav/a[1]").click()

    def test_UMICAccounting_MyListingsstatus(self):
        self.UMIC_MYAccountpage()
        time.sleep(4)
        self.chromedriver.find_element(By.ID, "Status-2").click()
        #Elementop=self.chromedriver.find_element(By.ID,"Status-2")
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))
        optIndex = random.randrange(0, len(elementOptlist))
        time.sleep(10)
        statusOption = WebDriverWait(self.chromedriver, 10). \
            until(EC.visibility_of_element_located((By.ID, "Status-2")))


        ''''
        ActionChains(self.chromedriver).move_to_element(statusOption).send_keys("Rejected").click().perform()
        time.sleep(10)
        ActionChains(self.chromedriver).\
            move_to_element(statusOption).send_keys("Approved").click().perform()
        '''

        '''
        for option in elementOptlist:
            print("Element" + option.text)
            option.click()
            break
        #Element=(self.chromedriver.find_element(By.ID, "Status-2"))
        '''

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
