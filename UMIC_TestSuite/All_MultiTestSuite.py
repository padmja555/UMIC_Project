import os
import time
import unittest
from datetime import datetime
from Config.UMICConfig import env_Config as cfg
from HTMLTestReports.HTMLTestRunner import HTMLTestRunner
#from UMIC.BR_Business_NT_TC import BR_Businesss_NT
from UMIC_PK.BR_Business_NT_TC import BR_Business_NT
from UMIC_PK.BR_Church_NTC import BR_church_NT
from UMIC_PK.BR_Individual_NT_TC import BR_Individual_NT
from UMIC_PK.BR_Professionl_NT_TC import BR_Profession_NT
from UMIC_PK.BR_Sublinks import BR_Sub_links_TC1
from UMIC_PK.Footer_CodeofConduct_TC import HomePage_FTC
from UMIC_PK.Footer_Internsships_TC import HomePage_FITC
from UMIC_PK.Footer_OurMission_TC import HomePage_FMTC
from UMIC_PK.Footer_Partners_TC import HomePage_FPTC
from UMIC_PK.Guidelines_TC import HomePage_GTC
from UMIC_PK.BusinessRegistration_Business_TC import BR_Businesss_TC
from UMIC_PK.BusinessRegistration_Chruch_TC import BR_Church_TC
from UMIC_PK.BusinessRegistration_Individual_TC import BR_Individual_TC
from UMIC_TestSuite.All_TestSuite import BR_Profession_TCL
from UMIC_TestSuite.SendEmail import UMICSendEmail
from Utils.CommonDriver import CommonDriver
from Utils.CommonUtils import CommonUtils
from UMIC_PK.HomePage_TC import HomePage_TC
from Utils.ZipFile import ZipFile

dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("./../Reports/", ".html")
CommonUtils.removeFiles("./../Reports/images/", ".png")
CommonUtils.removeFiles("./../Archives/", ".zip")
#listOfBrowser = ["CHROME"]
listOfBrowser = ["CHROME", "FIREFOX", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser
    # TestCaseList:TCL
    #HomePage_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_TC)
    BusinessRegistration_Business_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Businesss_TC)
    BusinessRegistration_Individual_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Individual_TC)
    BusinessRegistration_Chruch_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Church_TC)
    BR_Business_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Business_NT)
    BR_Church_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_church_NT)
    BR_Profession_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Profession_NT)
    BR_Individual_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Individual_NT)
    Footer_CodedConduct_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FTC)
    Footer_Intenship_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FITC)
    Footer_OurMission_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FMTC)
    Footer_Partners_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FPTC)
    Guidelines_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_GTC)

    #singleTestSuite = unittest.TestSuite([AboutPage_TCL])
    masterTestSuite = unittest.TestSuite(
        [ BusinessRegistration_Business_TCL,BusinessRegistration_Individual_TCL])
         #Footer_CodedConduct_TCL,Footer_Intenship_TCL,Footer_OurMission_TCL,Footer_Partners_TCL,Guidelines_TCL])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(
        dir + "\\..\\Reports\\UMIC_" + cfg.get("env") + "_AutomationSuit_Report_" + browser + "_" + today + ".html",
        "w")
    runner = HTMLTestRunner(stream=outfile, title='UMIC TestSuit Report', description='Acceptance Tests')

    # run the suite
    runner.run(masterTestSuite)
    #runner.run(singleTestSuite)
    outfile.close()
    time.sleep(5)

ZipFile().createZipFile()
print("Zip file is created")
time.sleep(120)
yahooObj = UMICSendEmail()
yahooObj.test_sendYahooMail()
# End of the zip file creation and send mail

