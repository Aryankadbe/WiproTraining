# import datetime
# #datetime formatting
# date = datetime.datetime.now()
# print("It's now: {:%d-%m-%Y %H:%M:%S}".format(date))

#pyhton logging levels

# import logging
# logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
# logging.debug("This indicates the debugging information")
# logging.info("This is just an information")
# logging.warning("This is a warning message")
# logging.error("This is an error message")
# logging.critical("This is a critical message")


import logging
logging.basicConfig(filename="newfile.txt",level=logging.DEBUG)
try:
    a= int(input("Enter First integer :"))
    b= int(input("Enter Second integer :"))
    print(a/b)
except(ZeroDivisionError,ValueError) as message:
    print(message)
    logging.exception(message)
print("Logging level is set up . Check 'newfile.txt'  for log details.")