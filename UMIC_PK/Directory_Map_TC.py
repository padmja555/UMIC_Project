import time
from selenium.webdriver.common.by import By
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg

class Directory_Map_TC(unittest.TestCase):
    SCREENSHOT_PATH = './../Reports/images/'
    UMICURL= cfg.get("UMICAPPURL")
    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()
    def test_Map_(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(5)
        stateList=self.chromedriver.find_elements(By.XPATH, "//*[@wized='map']")
        print("Total states list:", stateList.__len__())
        count= 1
        for stateEle in stateList:
            print("optionlist:[", stateEle.get_attribute("id") + "]")
            #if stateEle is None or get_attribute is None or get_attribute is empty string
            if(stateEle != None and
                    stateEle.get_attribute("id") != None and
                    stateEle.get_attribute("id") != ''
            ):
                print("inside IF")
                subTestName = str(count) + "_" + stateEle.get_attribute("id")
                count =count+ 1
                with self.subTest(subTestName):
                    screenShotName = self.SCREENSHOT_PATH + self._testMethodName + subTestName.rstrip() + '.png'
                    try:
                        stateEle.click()
                        self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                        time.sleep(2)
                    except:
                        print("expect state")
                        self.chromedriver.get_screenshot_as_file(screenShotName.strip())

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
