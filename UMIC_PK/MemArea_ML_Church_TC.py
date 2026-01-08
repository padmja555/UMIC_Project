import random
import time
from selenium.webdriver.common.by import By
import unittest
from selenium.common import NoSuchElementException
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg


class MemArea_ML_Church_TC(unittest.TestCase):
    SCREENSHOT_PATH =  '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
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
    def UMIC_MyListingPage(self):
        self.UMIC_MYAccountpage()
        self.chromedriver.find_element(By.XPATH,"//div[@class='w-icon-dropdown-toggle']").click()
        #self.chromedriver.find_element(By.XPATH, "//*[@id='w-dropdown-toggle-0']/div[2]").click()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH,"//a[normalize-space()='My Listings']").click()

    def test_ChruchLS(self):
        self.UMIC_MyListingPage()
        self.chromedriver.find_element(By.XPATH, "//div[normalize-space()='Church']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(2)
        #elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//select[@id='Status-2']//option")
        print("list of status:", len(elementOptlist))
        for i in range(10):
            optIndex = random.randrange(0, len(elementOptlist))
            subTestName = "_" + elementOptlist[optIndex].text
            print("subTestName:" + subTestName)
            with self.subTest(subTestName):
                screenShotName = self.SCREENSHOT_PATH + self._testMethodName + subTestName.rstrip() + '.png'
                elementOptlist[optIndex].click()
                self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                time.sleep(1)
                try:
                    self.chromedriver.find_element(By.ID, "name").clear()
                    self.chromedriver.find_element(By.ID, "name").send_keys("Shimla ChristChurch61")
                    self.chromedriver.find_element(By.ID, "name" )
                    #self.chromedriver.find_element(By.ID, "name").send_keys(Keys.ENTER)
                    eleSear = self.chromedriver.find_element(By.XPATH,
                                                             "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
                    print("text:", eleSear.text)
                    if (eleSear.text.find("results matching your search") >= 0):
                        print("results matching your search to passed")
                        sucessCount = +1
                except NoSuchElementException:
                    print("NoSuchElementExeption No Results found")
                    self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                    #pass
                    time.sleep(1)
                    print("sucessCount:", sucessCount)
                    if (sucessCount == elementOptlist):
                        self.assertTrue("results matching your search", True)
                    else:
                        self.assertFalse("results matching your search", False)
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