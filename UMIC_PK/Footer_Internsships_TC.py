import time
from selenium.webdriver.common.by import By
import unittest
from Config.UMICConfig import env_Config as cfg
from Utils.CommonDriver import CommonDriver

class HomePage_FITC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    UMICURL = cfg.get("UMICAPPURL")

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def test_UMIC_FooterPage_TC(self):
        self.chromedriver.get(self.UMICURL)
        self.chromedriver.find_element(By.XPATH, "(//a[@class='footer_link'])[5]").click()
        interresult = self.chromedriver.find_element(By.XPATH, "//p[normalize-space()='Resources']")
        print("hyperLinkList:", interresult.text)
        time.sleep(4)
        if interresult.text == "Resources":
                print("\n Inside if:" + interresult.text)
                self.assertFalse("UMIC Partners link is not working. Please create defect in JIRA.", False)
        else:
                print("\n Inside else:" + interresult.text)
                self.assertTrue("Sucessfuly A Businessof Application UMIC  ", True)
        print("I completed every thing")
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

