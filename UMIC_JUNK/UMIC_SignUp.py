import itertools
import time
import requests
from selenium.webdriver.common.by import By
from ddt import ddt, data, unpack, file_data, idata
import unittest
from Utils.CommonDriver import CommonDriver
from Config.UMICConfig import env_Config as cfg
from pathvalidate import sanitize_filename

class UMICMYSignupPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    EMAILADDRESS = "pamidi2021@yahoo.com"
    NAME = "Padmavathi"
    PASSWORD = "Sambrajyam$123"
    UMICURL = cfg.get("UMICAPPURL") + cfg.get("SIGNUPRURL")

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        # print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def UMIC_SignUpPage(self):
        self.chromedriver.get(self.UMICURL)

        if (cfg.get("env") == "TEST"):
            self.chromedriver.find_element(By.XPATH, "//input[@name=email]").send_keys(self.EMAILADDRESS)
        else:
            self.chromedriver.find_element(By.ID, "wf-sign-up-email").send_keys(self.EMAILADDRESS)
            self.chromedriver.find_element(By.ID, "wf-sign-up-name").send_keys(self.NAME)
            self.chromedriver.find_element(By.ID, "wf-sign-up-password").send_keys(self.PASSWORD)
            checkBoxTypeList = self.chromedriver.find_elements(By.XPATH, "//input[@data-name='Checkbox']")
            for checkType in checkBoxTypeList:
                if checkType.is_selected():
                    pass
                else:
                    checkType.click()
            time.sleep(3)
        self.chromedriver.find_element(By.XPATH, "//input[@type='submit']").click()
                                      # "//input[@class='w-users-userformbutton w-button']").click()


    def test_UMIC_SignUpPage(self):
        self.chromedriver.get(self.UMICURL)
        if (cfg.get("env") == "TEST"):
            print("This is executed")
            time.sleep(5)
            self.chromedriver.find_element(By.XPATH, "//input[@name='pastorFirstName']").send_keys("abcd")
            self.chromedriver.find_element(By.XPATH, "//input[@name='pastorMiddleName']").send_keys("bhgj")
            self.chromedriver.find_element(By.XPATH, "//input[@id='pastorLastName']").send_keys("kolla")
            self.chromedriver.find_element(By.XPATH, "//input[@name='email']").send_keys(self.EMAILADDRESS)
            self.chromedriver.find_element(By.XPATH, "//input[@id='Password']").send_keys("Sambrajyam$123")
            self.chromedriver.find_element(By.XPATH, "//input[@id='terms']").click()
            self.chromedriver.find_element(By.XPATH,"//p[normalize-space()='Sign Up']").click()
                                           #"/html/body/div/div[3]/div/div/div/div/div/div[2]/div/form/a").click()
        else:
                self.chromedriver.find_element(By.ID, "wf-sign-up-email").send_keys(self.EMAILADDRESS)
                self.chromedriver.find_element(By.ID, "wf-sign-up-name").send_keys(self.NAME)
                self.chromedriver.find_element(By.ID, "wf-sign-up-password").send_keys(self.PASSWORD)
                checkBoxTypeList = self.chromedriver.find_elements(By.XPATH, "//input[@data-name='Checkbox']")
                for checkType in checkBoxTypeList:
                    if checkType.is_selected():
                        pass
                    else:
                        checkType.click()
                time.sleep(3)
                self.chromedriver.find_element(By.XPATH,"//input[@type='submit']").click()
        time.sleep(5)

        if (cfg.get("env") != "TEST"):
            print("This is executed")
            result = self.chromedriver.find_element(By.XPATH, "//h2[normalize-space()='Verification Required']")
            print("Verficationresult:", result.text)
            time.sleep(7)
            if (result.text == "Sign in Account"):
                print("\n Inside if:" + result.text)
                self.assertTrue("Sucessfuly Sign of Application UMIC  ", True)
            else:
                print("\n Inside else:" + result.text)
        print("I completed every thing")
        time.sleep(10)

    @unittest.skipIf(cfg.get("env")=="TEST", "Skip TEST env")
    def test_01_UMIC_ExistingSignUpPage(self):
        self.chromedriver.get(self.UMICURL)
        time.sleep(2)
        self.UMIC_SignUpPage()
        time.sleep(2)
        signUpAcc=self.chromedriver.find_element(By.XPATH, "//div[@class='user-form-error-msg']").text
        time.sleep(2)
        print("Signup page is created:", signUpAcc)
        if (signUpAcc == "An account with this email address already exists. Log in or reset your password."):
            print("Alredy accout is signup:", signUpAcc)
            self.assertTrue("Already have an account", True)
        else:
            print("you did not sign up")
            self.assertFalse("You create signup Account)", False)

    def test_UMIC_SignUp_sublinks(self):
        self.chromedriver.get(self.UMICURL)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        # print("#of hyperlinksPage-" + str(hyperLinkList.__sizeof__()))
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            urlName = sanitize_filename(urlName)
            subTestName = "_Test_UrlName_" + str(myCount) + "_" + urlName
            with self.subTest(subTestName, mylink=mylink):
                screenShotName = self._testMethodName + subTestName.strip()
                screenShotName = self.SCREENSHOT_PATH + screenShotName.rstrip() + '.png'
                self.chromedriver.get_screenshot_as_file(screenShotName.strip())
                #print("screenShotName:", screenShotName)
                #response = requests.get(url)
                #if response.status_code == 200:
                 #   self.assertTrue(subTestName, True)
                    # print(subTestName + " testing SUCCESSFUL")
                #else:
                    #errorMsg = "UrlName:" + urlName + ",URL:" + url + " is Broken with Errorcode:" + response.status_code
                    #self.assertFalse(errorMsg, False)
                    # print(subTestName + " testing FAILED")

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()")
        self.chromedriver.close()
        self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
