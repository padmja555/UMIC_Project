statusOption = WebDriverWait(self.chromedriver, 10). \
    until(EC.visibility_of_element_located((By.ID, "Status-2")))

sucessCount=0
        for i in range(elementOptlist):
            print("total optional:", i)
            statusOption=random.randrange( statusOption)
            print("selection option:" , statusOption)
            myOption=drp.select_by_index(statusOption)
            time.sleep(7)