import requests
from selenium import webdriver

from selenium.webdriver.common.by import By
import time
import unittest

from Utils.CommonDriver import CommonDriver


class UMICLink_TC(unittest.TestCase):
    SCREENSHOT_PATH = 'reports/images/'


    @classmethod
    def setUpClass(self):
        self.driver = CommonDriver().getDriver()

    def setUp(self):
        # self.chromedriver=CommonDriver().getDriver()
        print("I am set up")

    def test_Login_Valid1(self):
        #https: // umic - 56d5b6.webflow.io /
        self.driver.get("https://umic-56d5b6.webflow.io/")

        time.sleep(2)
        self.driver.find_element(By.XPATH,
                                 #"/html/body/div[1]/div[1]/a").is_displayed)
                                 "//a[@aria-label='home']//img").is_displayed()
        print("UMIC TiTle is displayed")

    def test_listlinks(self):
        self.driver.get("https://umic-56d5b6.webflow.io/")
        lin=self.driver.find_elements(By.XPATH, '//a[@href]')
        print("Total of number of links :", len(lin))
        for link in lin:
            print(link.text)

    def test_links(self):
        self.driver.get("https://umic-56d5b6.webflow.io/")
        allLinks=self.driver.find_elements(By.TAG_NAME,'//a[@href]')
        count =0
        for link in allLinks:
            #url=link.get_attribute('href')
            #self.driver.get(url)
            res=requests.head(url)

            if res.status_code==200:
                print("Sucess")
            else:
                print("fallure")
            """
            if res.status_code !=200:
                print(url, "is broken link")
                count+=1
            else:
                print(url, "is vaild link")
            """
        print("Tottal number of broken links ", count)
    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.driver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        self.driver.close()
        self.driver.quit()
        print("Test Completed")



if __name__ == "__main__":
    unittest.main(verbosity=2)

