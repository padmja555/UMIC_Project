import zipfile

print("zip is started")
zipfile1 = zipfile.ZipFile('filesZip.zip', 'w')
zipfile1.write('Uploadfile.Divya.txt', compress_type=zipfile.ZIP_DEFLATED)
zipfile1.write('Uploadfile.Sri.txt', compress_type=zipfile.ZIP_DEFLATED)

zipfile1.close()