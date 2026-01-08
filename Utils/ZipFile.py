import datetime
import shutil
import time


class ZipFile():
    SOURCEFOLDER = "../Reports"
    TARGETFOLDER = "../Archives/UMIC_Test_Reports_"

    def createZipFile(self):
        myDay = datetime.datetime.now().strftime('%m%d%Y')
        print("zip is started")
        shutil.make_archive(self.TARGETFOLDER + myDay, "zip", self.SOURCEFOLDER)
        time.sleep(10)
