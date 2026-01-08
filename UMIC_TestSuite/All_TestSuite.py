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
from UMIC_PK.Listings_Individual_viewMore_TC import Listings_Individual_View_TC
from UMIC_PK.Listings_Professional_viewMore_TC import Listings_Professional_View_TC
from UMIC_PK.Listings_church_ViewsMore_TC import Listings_ChurchView_TC
from UMIC_PK.MemberArea_Login_NTC import MemberArea_Login_NTC
from UMIC_PK.MemArea_ML_Profession_TC_ import MemArea_ML_Profession_TC
from UMIC_PK.About_TC import AboutPage_TC
from UMIC_PK.BusinessRegistration_Business_TC import BR_Businesss_TC
from UMIC_PK.BusinessRegistration_Chruch_TC import BR_Church_TC
from UMIC_PK.BusinessRegistration_Individual_TC import BR_Individual_TC
#from UMIC_PK.BusinessRegistration_Pastorold_TC import BR_Pastor_TC
from UMIC_PK.BusinessRegistration_Professionl_TC import BR_Profession_TC
from UMIC_PK.Contact_TC import ContactPage_TC
from UMIC_PK.FAQSPage_TC import FAQsPage_TC
from UMIC_PK.Listings_BRSublinks_TC import BR_Sublinks_TC
from UMIC_PK.Listings_Business_ViewMore_TC import Listings_Business_View_TC
from UMIC_PK.MemArea_ML_Business_TC import MemArea_ML_Business_TC
from UMIC_PK.MemArea_ML_Church_TC import MemArea_ML_Church_TC
from UMIC_PK.MemArea_ML_Individual_TC import MemArea_ML_Individual_TC
from UMIC_PK.MemberArea_MyListings_TC import MemberMyListings_TC1
from UMIC_PK.Directory_Map_TC import Directory_Map_TC
from UMIC_PK.MyListing_BR_Church_Update_TC import MemArea_MLChurch_TC
from UMIC_PK.MyListing_BR_Indidual_Update_TC import  MemArea_MLIndidual_TC
from UMIC_PK.MyListing_BR_Profession_Update_TC import MemArea_MLProfession_TC
from UMIC_PK.SignUP_TC import MYSignupPage_TC
from UMIC_PK.MyListing_BR_Business_Update_TC import MemArea_MLBusiness_TC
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
listOfBrowser = ["CHROME"]
#listOfBrowser = [ "FIREFOX", "EDGE", "CHROME"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser

    # TestCaseList:TCL
    HomePage_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_TC)
    AboutPage_TCL = unittest.TestLoader().loadTestsFromTestCase(AboutPage_TC)
    Contact_TCL = unittest.TestLoader().loadTestsFromTestCase(ContactPage_TC)
    FAQsPage_TCL = unittest.TestLoader().loadTestsFromTestCase(FAQsPage_TC)
    MemberArea_MyListings_TCL = unittest.TestLoader().loadTestsFromTestCase(MemberMyListings_TC1)
    MemArea_ML_Church_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_ML_Church_TC)
    MemArea_ML_Professional_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_ML_Profession_TC)
    MemArea_ML_Business_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_ML_Business_TC)
    MemArea_ML_Individual_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_ML_Individual_TC)
    Directory_Map_TCL = unittest.TestLoader().loadTestsFromTestCase(Directory_Map_TC)
    BusinessRegistration_Business_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Businesss_TC)
    BusinessRegistration_Individual_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Individual_TC)
    BR_Profession_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Profession_TC)
    SignUp_TCL = unittest.TestLoader().loadTestsFromTestCase(MYSignupPage_TC)
    #BR_Profession_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Profession_TC)
    BusinessRegistration_Chruch_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Church_TC)
    Listings_Business_ViewMore_TCL = unittest.TestLoader().loadTestsFromTestCase(Listings_Business_View_TC)
    Listings_Church_ViewMore_TCL = unittest.TestLoader().loadTestsFromTestCase(Listings_ChurchView_TC)
    Listings_Profession_ViewMore_TCL = unittest.TestLoader().loadTestsFromTestCase(Listings_Professional_View_TC)
    Listings_Indidual_ViewMore_TCL = unittest.TestLoader().loadTestsFromTestCase(Listings_Individual_View_TC)
    Listings_BRSublinks_TCL = unittest.TestLoader().loadTestsFromTestCase(BR_Sublinks_TC)
    BR_Sublinks_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Sub_links_TC1)
    MemberArea_Login_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( MemberArea_Login_NTC)
    BR_Business_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Business_NT)
    BR_Church_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_church_NT)
    BR_Profession_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Profession_NT)
    BR_Individual_NTC_TCL = unittest.TestLoader().loadTestsFromTestCase( BR_Individual_NT)
    MyListing_BR_Business_TCL =unittest.TestLoader().loadTestsFromTestCase( MemArea_MLBusiness_TC)
    MyListing_BR_Church_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_MLChurch_TC)
    MyListing_BR_Profession_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_MLProfession_TC)
    MyListing_BR_Indidual_TCL = unittest.TestLoader().loadTestsFromTestCase(MemArea_MLIndidual_TC)
    Footer_CodedConduct_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FTC)
    Footer_Intenship_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FITC)
    Footer_OurMission_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FMTC)
    Footer_Partners_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_FPTC)
    Guidelines_TCL = unittest.TestLoader().loadTestsFromTestCase(HomePage_GTC)

    singleTestSuite = unittest.TestSuite([AboutPage_TCL])
    masterTestSuite = unittest.TestSuite(
        [HomePage_TCL, AboutPage_TCL, Contact_TCL, FAQsPage_TCL, MemberArea_MyListings_TCL,
         MemArea_ML_Church_TCL, MemArea_ML_Professional_TCL, MemArea_ML_Business_TCL,Listings_BRSublinks_TCL,
         Directory_Map_TCL, BusinessRegistration_Business_TCL,BusinessRegistration_Individual_TCL, SignUp_TCL,
         BR_Profession_TCL, BusinessRegistration_Chruch_TCL,MemberArea_Login_NTC_TCL,
         Listings_Business_ViewMore_TCL, MemArea_ML_Individual_TCL, BR_Sublinks_TCL, BR_Church_NTC_TCL,
         BR_Business_NTC_TCL, BR_Profession_NTC_TCL,BR_Individual_NTC_TCL,MyListing_BR_Church_TCL,
         MyListing_BR_Profession_TCL,Footer_CodedConduct_TCL,Footer_Intenship_TCL,Footer_OurMission_TCL,
         Footer_Partners_TCL,Guidelines_TCL,MyListing_BR_Indidual_TCL,Listings_Church_ViewMore_TCL,Listings_Profession_ViewMore_TCL
         ,Listings_Indidual_ViewMore_TCL])

    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)
    # open the report file
    outfile = open(
        dir + "\\..\\Reports\\UMIC_" + cfg.get("env") + "_AutomationSuit_Report_" + browser + "_" + today + ".html",
        "w")
    runner = HTMLTestRunner(stream=outfile, title='UMIC TestSuit Report', description='Acceptance Tests')

    # run the suite
    #runner.run(masterTestSuite)
    runner.run(singleTestSuite)
    outfile.close()
    time.sleep(5)
'''
ZipFile().createZipFile()
print("Zip file is created")
time.sleep(120)
yahooObj = UMICSendEmail()
yahooObj.test_sendYahooMail()
# End of the zip file creation and send mail
'''
