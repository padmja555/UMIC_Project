import os
import random
import string


class CommonUtils():

    def removeFiles(dirPath, fileType):
        print("dirpPth:",dirPath)
        filelist = [f for f in os.listdir(dirPath) if f.endswith(fileType)]
        for f in filelist:
            print("file deleting dirpPth:", dirPath + f)
            os.remove(os.path.join(dirPath, f))

    def removeSpecialCharcters(inputString):
        outpurString = "".join(ch for ch in inputString if ch.isalnum())
        outpurString.replace(":" '.')
        return outpurString

    def checkSpecialCharcter(url):
        if (url.find("@") > 0 or url.find("mail") > 0
                or url.find("tel:") >= 0 or url.find("phone") >= 0
                or url.find("//webflow.com") >= 0):
            print("IF Inside SubTest-url:", url)
            return True
        else:
            print("ELSE-Inside SubTest-url:", url)
            return False

    def randomStringwithDigitsAndSymbols(stringLength=10):
        """Generate a random string of letters, digits and special characters """
        # password_characters
        string.ascii_letters + string.digits + string.punctuation
        password_characters = string.digits + string.ascii_letters
        return ''.join(random.choice(password_characters) for i in range(stringLength))