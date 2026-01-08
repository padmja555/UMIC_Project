import os
import time
import unittest
from datetime import datetime
from UMIC_PK.HomePage_TC import Padma_UMICHomePageTest
from Config.UMICConfig import env_Config as cfg
from HTMLTestReports.HTMLTestRunner import HTMLTestRunner
from Utils.CommonDriver import CommonDriver
from Utils.CommonUtils import CommonUtils
from UMIC_PK.HomePage_TC import UMICHomePageTest_TC0407
from UMIC_PK.About_TC import UMICAboutPageTest
from UMIC_PK.Contact_TC import UMICContactPageTest
from UMIC_JUNK.MyAccountPage_TC import UMICMYAccountPageTest
from UMIC_PK.FAQSPage_TC import UMICFAQsPageTest
from UMIC_JUNK.UMIC_SignUp_TC import UMICMYSignupPageTest
from UMIC.UMIC_Dev_BusinessListings_TC import UMICBusinessListingsPageTest
from UMIC.UMIC_TEST_AccountPage_TC import UMICMYAccountPage1Test
from UMIC_PK.BusinessRegistration_TC import UMICBusinessRegistrationPageTest
from UMIC_PK.BusinessRegistration_Business_TC import UMICBusinessRegistration_BusinessTEST
from UMIC_PK.BusinessRegistration_Chruch_TC import UMICBRegistration_churchTEST


dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("./../Reports/", ".html")
CommonUtils.removeFiles("./../Reports/images/", ".png")
CommonUtils.removeFiles("./../Archives/", ".zip")
listOfBrowser = ["CHROME"]
# listOfBrowser = ["FIREFOX", "CHROME", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser
    # TestCaseList:TCL
    UMICPA_Homepage_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICHomePageTest_TC0407)
    UMIC_HomePageTest_TCL = unittest.TestLoader().loadTestsFromTestCase(Padma_UMICHomePageTest)
    UMICContactPageTest_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICContactPageTest)
    UMICBusinessListingPageTest_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICBusinessListingsPageTest)
    UMIC_MyAccountpage_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICMYAccountPageTest)
    UMIC_About_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICAboutPageTest)
    UMICFAQsPageTest_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICFAQsPageTest)
    UMICSignupPageTest_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICMYSignupPageTest)
    UMIC_Dev_BusinessListings_TCL=unittest.TestLoader().loadTestsFromTestCase(UMICBusinessRegistrationPageTest)
    UMIC_TEST_AccountPage_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICMYAccountPage1Test)
    UMIC_TEST_BusinessRegistration_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICBusinessRegistrationPageTest)
    UMIC_BusinessRegistration_Business_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICBusinessRegistration_BusinessTEST)
    UMIC_BusinessRegistration_Chruch_TCL = unittest.TestLoader().loadTestsFromTestCase(UMICBRegistration_churchTEST)

    sanityTestSuite = unittest.TestSuite(
        [UMIC_HomePageTest_TCL, UMICContactPageTest_TCL, UMICBusinessListingPageTest_TCL, UMIC_MyAccountpage_TCL,
         UMIC_About_TCL, UMICFAQsPageTest_TCL, UMICSignupPageTest_TCL,UMIC_TEST_AccountPage_TCL,UMIC_TEST_BusinessRegistration_TCL,
         UMIC_BusinessRegistration_Business_TCL,UMIC_BusinessRegistration_Chruch_TCL])

    # DDT_IFEE_NewAssignment_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewAssignmentTest_DDT)
    # DDT_IFEE_NewContent_DDT_Tcs = unittest.TestLoader().loadTestsFromTestCase(NewContentTest_DDT)
    SingleTestSuite = unittest.TestSuite([UMICPA_Homepage_TCL])
    sanityTestSuite = unittest.TestSuite(
        [UMIC_HomePageTest_TCL, UMICContactPageTest_TCL, UMICBusinessListingPageTest_TCL,
         UMIC_MyAccountpage_TCL, UMIC_About_TCL,UMIC_Dev_BusinessListings_TCL,
         UMICFAQsPageTest_TCL, UMICSignupPageTest_TCL,UMIC_TEST_AccountPage_TCL,
         UMIC_TEST_BusinessRegistration_TCL,UMIC_BusinessRegistration_Business_TCL,UMIC_BusinessRegistration_Chruch_TCL])

    # DDTSingleTestSuite = unittest.TestSuite([UMIC_Homepage_Tcs])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(dir + "\\..\\Reports\\UMIC_" + cfg.get("env") + "_TestSuit_Report_" + browser + "_" + today + ".html",
                   "w")
    runner = HTMLTestRunner(stream=outfile, title='UMIC TestSuit Report', description='Acceptance Tests')

    # run the suite
    #runner.run(sanityTestSuite)
    runner.run(SingleTestSuite)
    outfile.close()
    time.sleep(5)
