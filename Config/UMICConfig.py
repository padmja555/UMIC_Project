import configparser
import iniconfig

# DEV-Development env; TEST-Testing Enviorment; PREPROD/UAT-Pre Production Enviorment; PROD- Production Enviorment
# UMIC PRODLINK
env_Config_PROD = {
    "chromedriver-path": "C:/Driver1/chromedriver_win32/chromedriver.exe",
    "env": "PROD",
    "UMICAPPURL": "https://umic-56d5b6.webflow.io/",
    "ABOUTURL": "about-us",
    "CONTACTURL": "contact-us",
    "BUSINESSLISTINGURL": "business-listings",
    "FAQPAGEURL": "faq",
    "ACCOUNTPAGEURL": "user-account",
    "RESTPASSWORD": "reset-password",
    "SIGNUPRURL": "sign-up"
}

# UMIC_DEVLINK
env_Config_DEV = {
    "chromedriver-path": "C:/Driver1/chromedriver_win32/chromedriver.exe",
    "env": "DEV",
    "UMICAPPURL": "https://umic-dev.webflow.io/",
    "ABOUTURL": "about-us",
    "CONTACTURL": "contact-us",
    "BUSINESSLISTINGURL": "business-listings",
    "FAQPAGEURL": "faq",
    "ACCOUNTPAGEURL": "user-account",
    "RESTPASSWORD": "reset-password",
    "SIGNUPRURL": "sign-up"
}
# UMIC_wizedLINK
env_Config_TEST = {
    "chromedriver-path": "C:/Driver1/chromedriver_win32/chromedriver.exe",
    "env": "TEST",
    "UMICAPPURL": "https://umic-wized.webflow.io/",
    "ABOUTURL": "about",
    "CONTACTURL": "contact-us",
    "BUSINESSREGISTRATIONURL": "business-registration",
    "BUSINESSLISTINGURL": "listings",
    "FAQPAGEURL": "faqs",
    "ACCOUNTPAGEURL": "user-account",
    "ACCOUNTPAGELOGINURL"   :"log-in",
    #"ACCOUNTMYLISTINGLISTINGURL": "my-listings",
    "RESTPASSWORD": "reset-password",
    "SIGNUPRURL": "sign-up"
}
env_Config = {}
# PROD, DEV,wized
env = "TEST"
if (env == "PROD"):
    env_Config = env_Config_PROD
    # print("env_Config_PROD:", env_Config)
elif (env == "TEST"):
    env_Config = env_Config_TEST
    # print("env_Config_DEV:", env_Config)
elif (env == "DEV"):
    env_Config = env_Config_DEV
    # print("env_Config_DEV:", env_Config)
