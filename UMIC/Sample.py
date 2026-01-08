import zipfile

print("zip is started")
zipfile1 = zipfile.ZipFile('Attachment.zip', 'w')
zipfile1.write('uploadfile1.sri.txt', compress_type=zipfile.ZIP_DEFLATED)
zipfile1.write('uploadfile1.txt', compress_type=zipfile.ZIP_DEFLATED)

zipfile1.close()