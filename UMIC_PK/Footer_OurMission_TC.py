import time
from selenium.webdriver.common.by import By
import unittest
from Config.UMICConfig import env_Config as cfg
from Utils.CommonDriver import CommonDriver

class HomePage_FMTC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL")

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def test_UMIC_FooterPage_TC(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "//a[@class='footer_link']").click()
        ourmissionresult = self.chromedriver.find_element(By.XPATH, "//p[normalize-space()='Company']")
        print("hyperLinkList:", ourmissionresult.text)
        time.sleep(4)
        if ourmissionresult.text == "Company":
                print("\n Inside if:" + ourmissionresult.text)
                self.assertTrue("Sucessfuly A ourmission Application UMIC  ", True)

        else:
                print("\n Inside else:" + ourmissionresult.text)
                self.assertFalse("Sucessfuly A ourmission Application UMIC  ", False)
        print("I completed every thing")
        '''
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
            '''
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

