import selenium
from openpyxl import load_workbook
#from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.options import Options
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium import webdriver


class CommonDriver():
    #C:\Srasys-2023\UMIC\pythonProject1\Drivers
    '''
    CHROME = "C:/Srasys-2023/UMIC/pythonProject1/Drivers/chromedriver_win32/chromedriver.exe"
    EDGE = "C:/Srasys-2023/UMIC/pythonProject1/Drivers/edgedriver_win64/msedgedriver.exe"
    FIREFOX ="C:/Srasys-2023/UMIC/pythonProject1/Drivers/geckodriver-v0.32.0-win32/geckodriver.exe"
    '''
    SCREENSHOT_PATH = 'Reports/images/'
    browserName ="EDGE"
    def getDriver(self):
        print("CommonDriver.browserName:", self.browserName)
        if(self.browserName=="EDGE"):
            CHROME_path = "C:/Driver1/chromedriver_win32/chromedriver.exe"
            print("I am in the chrome browser")
            #self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager(path='C:\\Srasys-2024\\NWW\\Drivers').install()))
            self.driver = webdriver.Chrome(CHROME_path)
            self.driver.implicitly_wait(5)


            '''
            #self.driver = webdriver.Chrome(self.CHROME)
            #self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager(path="./../Drivers").install()))
            self.driver = webdriver.Chrome(ChromeDriverManager().install())
            #self.driver = webdriver.Chrome(ChromeDriverManager(path="./../Drivers").install())
            #options = selenium.webdriver.ChromeOptions()
            '''
        elif(self.browserName=="EDGE"):
              #self.driver = webdriver.Edge(self.EDGE)
              self.driver = webdriver.Edge(
                  service=EdgeService(EdgeChromiumDriverManager(path="./../Drivers").install()))
        elif(self.browserName =="FIREFOX"):
            firefox_options = Options()
            firefox_options.binary_location = r'C:\Users\padma.DESKTOP-ODC64OD\AppData\Local\Mozilla Firefox\firefox.exe'

            self.driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager(path="./../Drivers").install()),
                                            options=firefox_options)
            #time.sleep(5)
            self.driver.set_page_load_timeout(30)

        self.driver.implicitly_wait(5)
        self.driver.maximize_window()
        return self.driver