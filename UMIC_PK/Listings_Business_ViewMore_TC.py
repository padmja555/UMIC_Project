import random
import time
from selenium.webdriver.common.by import By
import unittest
from selenium.common import NoSuchElementException
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class Listings_Business_View_TC(unittest.TestCase):
    SCREENSHOT_PATH =  '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("BUSINESSLISTINGURL"))

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()
    def test_UMIC_BusinessMainLinks(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-1']").click()
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-2']").click()
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-3']").click()
    def test_BusinessListing(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        self.chromedriver.find_element(By.ID, "name").click()
        time.sleep(3)
        self.chromedriver.find_element(By.ID, "state-filter").click()
        time.sleep(2)
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))
        optIndex = random.randrange(0, len(elementOptlist))
        print("optIndex:", optIndex)
        elementOptlist[optIndex].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("Srasys123")

            eleSear = self.chromedriver.find_element(By.XPATH,
                                                     "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                # return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            # pass
            self.assertFalse("results matching your search", True)
    def test_BusinesssearchLisiting(self):
        self.chromedriver.get(self.UMICURL)
        #self.chromedriver.find_element(By.XPATH, "//a[@id='w-tabs-0-data-w-tab-0']").click()
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//select[@id='state-filter']").click()
        time.sleep(2)
        elementOptlist = self.chromedriver.find_elements(By.XPATH, "//option")
        print("list of status:", len(elementOptlist))
        optIndex = random.randrange(0, len(elementOptlist))
        print("optIndex:", optIndex)
        elementOptlist[optIndex].click()
        try:
            self.chromedriver.find_element(By.ID, "name").send_keys("snapadeal-6")

            eleSear = self.chromedriver.find_element(By.XPATH,
                                                     "//div[@id='w-tabs-0-data-w-pane-0']//p[@class='listings_search-results'][contains(text(),'Showing')]")
            print("text:", eleSear.text)
            if eleSear.text != "results matching your search":
                print("results matching your search to passed")
                self.assertTrue("results matching your search", True)
                # return
        except NoSuchElementException:
            print("NoSuchElementExeption No Results found")
            # pass
            self.assertFalse("results matching your search", True)

    def Busines_viewmore(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        self.chromedriver.find_element(By.XPATH,"/html[1]/body[1]/div[1]/main[1]/section[1]/div[1]/div[1]/div[3]/div[2]/div[1]/div[1]/div[1]/div[1]/a[1]/p[1]").click()
                                       #"//div[@class='listings_list']//div[1]//a[1]//p[1]").click()
        result = self.chromedriver.find_element(By.XPATH, "//p[@id='w-node-_092007fd-8eeb-2c72-282f-a09cda5abae9-0f56c9f3']")
        print("Verficationresult:", result.text)
        time.sleep(2)
        if result.text != "Contact Information":
                print("\n Inside else:" + result.text)
        else:
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly A Businessof Application UMIC  ", True)
        print("I completed every thing")
    def test_Business_googlemap(self):
        self.Busines_viewmore()
        time.sleep(3)
        self.chromedriver.find_element(By.XPATH,"//a[@wized='businesspage_business_location']").click()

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