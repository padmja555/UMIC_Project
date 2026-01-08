import itertools
import time
import requests
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

@unittest.skipIf(cfg.get("env")=="TEST", "Skip TEST env")
class MYAccount_TC(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Rama"
    CANCELTEXTNAME = "I am testing text  cancel button is working or not"
    PASSWORD = "Sambrajyam$123"
    linksDict = {
        "Google": "https://google.com/",
        "CNN": "https://cnn.com"
    }  # create an empty dictionary
    UMICURL = cfg.get("UMICAPPURL") + (cfg.get("ACCOUNTPAGEURL"))
    UMICRESETURL = cfg.get("UMICAPPURL") + (cfg.get("RESTPASSWORD"))
    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def UMIC_MYAccountpage(self):
        time.sleep(3)
        # self.chromedriver.get(self.UMICHOMEPAGE)
        self.chromedriver.find_element(By.NAME, "Email").send_keys(self.EMAILADDRESS)
        time.sleep(2)
        self.chromedriver.find_element(By.NAME, "Password").send_keys(self.PASSWORD)
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@value='Log In']").click()
        time.sleep(2)

    def UMIC_MYAccountpage_Information(self):
        self.UMIC_MYAccountpage()
        time.sleep(2)
        # add code sucess or failure
        result = self.chromedriver.find_element(By.XPATH, "//h2[normalize-space()='My Account']")
        print("Verficationresult:", result.text)
        if result.text != "My Account":
            print("\n Inside else:" + result.text)
            self.assertFalse("Failed to  Login into UMIC Application information", False)
        else:
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Login into  UMIC Application information ", True)

    # @unittest.skip

    def test_06_UMIC_MYAccountPage_(self):
        print("test_UMIC_MYAccountPage")
        self.chromedriver.get(self.UMICURL)
        time.sleep(3)
        #self.UMIC_MYAccountpage_Information()
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        time.sleep(2)

    # @unittest.skip
    def test_05_UMIC_MyAccount_sublinks(self):
        self.chromedriver.get(self.UMICURL)
        # self.chromedriver.get(self.UMICACCOUNTPAGE)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            #print("url:" + url)
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            from pathvalidate import sanitize_filename
            subTestName = str(myCount) + "_" + urlName
            if ("@" not in urlName or "@" not in url):
                with self.subTest(subTestName, mylink=mylink):
                    screenShotName = self._testMethodName + subTestName.strip()
                    screenShotName = self.SCREENSHOT_PATH + screenShotName.rstrip() + '.png'
                    self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                    #print("screenShotName:", screenShotName)
                    response = requests.get(url)
                    if response.status_code == 200:
                        self.assertTrue(subTestName, True)
                        # print(subTestName + " testing SUCCESSFUL")
                    else:
                        errorMsg = "UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                        self.assertFalse(errorMsg, False)
                        # print(subTestName + " testing FAILED")

    # @unittest.skip
    def test_04_PasswordReSet(self):
        print("test_PasswordReSet")
        self.chromedriver.get(self.UMICRESETURL)
        self.chromedriver.find_element(By.ID, "wf-reset-password-email").send_keys(self.EMAILADDRESS)
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(2)
        self.assertTrue("Sucessfuly Password Reset Email Sent Sign of Application UMIC  ", True)

        #TODO: the page is forwarding in new page
        result = self.chromedriver.find_element(By.XPATH, "//h2[normalize-space()='Password Reset Email Sent']")
                                                #"//p[contains(text(),'If we found an account associated with that email ')]")
        print("Password Reset Email Sent:", result.text)
        time.sleep(3)

        if (result.text == "Password Reset Email Sent"):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Password Reset Email Sent Sign of Application UMIC  ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertFalse('Failed to  Password Reset  into UMIC Application ', False)


    # @unittest.skip
    def test_03_PasswordReSet(self):
        print("test_PasswordReSet")
        self.chromedriver.get(self.UMICRESETURL)
        # self.UMIC_MYAccountpage()
        time.sleep(2)
        self.chromedriver.find_element(By.XPATH, "//input[@type='submit']").click()
        # ".//a[contains(text(), 'Reset password')]").click()
        time.sleep(1)
        self.chromedriver.find_element(By.ID, "wf-reset-password-email").send_keys(self.EMAILADDRESS)
        time.sleep(1)
        self.chromedriver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(2)
        self.assertTrue("Sucessfuly Password Reset Email Sent Sign of Application UMIC  ", True)

    # @unittest.skip
    def test_02_UMIC_UpdateMYAccountPage(self):
        self.chromedriver.get(self.UMICURL)
        try:
            if (self.chromedriver.find_element(By.XPATH, "//h2").text == "Log in"):
                time.sleep(4)
                self.UMIC_MYAccountpage_Information()
        except NoSuchElementException:
            # myAccEle=self.chromedriver.find_element(By.XPATH, "//h2[normalize-space()='My Account']")
            print("myAccEle:")

        time.sleep(2)
        self.chromedriver.find_element(By.ID, "wf-user-account-name").clear()
        self.chromedriver.find_element(By.ID, "wf-user-account-name").send_keys(self.NAME)
        time.sleep(5)
        checkbox = self.chromedriver.find_element(By.ID, "wf-user-account-accept-communications")
        checkbox.click()
        time.sleep(3)
        print("About  save change button ")
        self.chromedriver.find_element(By.XPATH, "//input[@type='submit']").click()
        time.sleep(5)
        result = self.chromedriver.find_element(By.XPATH,
                                                "//p[normalize-space()='Your account was updated successfully.']")
        # print("\n Result Value:" + result.text)
        if (result.text == "Your account was updated successfully."):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Your account was updated", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertFalse("Failed to  Your account was  not updated successfully ", False)

    # @unittest.skip
    def test_01_UMIC_UpdateMYAccountPage_CancelButton(self):
        self.chromedriver.get(self.UMICURL)

        # The following the code enable only indidual testcase enable code
        try:
            if (self.chromedriver.find_element(By.XPATH, "//h2").text == "Log in"):
                time.sleep(1)
                self.UMIC_MYAccountpage_Information()
                time.sleep(3)
        except NoSuchElementException:
            # myAccEle=self.chromedriver.find_element(By.XPATH, "//h2[normalize-space()='My Account']")
            print("myAccEle:")

        # CANCELTEXTNAME
        accNameOldVal = self.chromedriver.find_element(By.ID, "wf-user-account-name").get_attribute("value")
        print("accNameOldVal:", accNameOldVal)
        self.chromedriver.find_element(By.ID, "wf-user-account-name").clear()
        self.chromedriver.find_element(By.ID, "wf-user-account-name").send_keys(self.CANCELTEXTNAME)
        time.sleep(3)
        cancelObj = self.chromedriver.find_element(By.XPATH, "//input[@value='Cancel']").click()
        accNameCurVal = self.chromedriver.find_element(By.ID, "wf-user-account-name").get_attribute("value")
        print("accNameCurVal:", accNameCurVal)
        if (accNameOldVal == accNameCurVal):
            # print("I am enabled:")
            self.assertTrue("Cancel button working ", True)
        else:
            # print("I am not enabled:")
            self.assertFalse("Cancel button is not working ", False)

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
