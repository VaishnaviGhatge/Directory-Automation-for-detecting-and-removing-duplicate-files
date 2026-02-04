import hashlib
import os
import sys
import time

def Checksum(file_path):

    fobj = open(file_path,'rb')
    hobj = hashlib.md5()
    Buffer = fobj.read(1024)

    while len(Buffer) > 0:
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()
    
    return hobj.hexdigest()

def Checkdirectory(DirectoryName):

    ret = False

    ret = os.path.exists(DirectoryName)
    if (ret == False):
        print("Directory with that name does not exists")
        return
    
    ret = os.path.isdir(DirectoryName)
    if(ret == False):
        print("It is not a directory")
        return
    
    for FolderName, SubFolderName, FileName in os.walk(DirectoryName):
        for fname in FileName:
            fname = os.path.join(FolderName,fname)
            checksum = Checksum(fname)
            print(f"The checksum of the file. {fname} is {checksum}")

def Findduplicate(DirectoryName):

    ret = False

    ret = os.path.exists(DirectoryName)
    if (ret == False):
        print("Directory with that name does not exists")
        return
    
    ret = os.path.isdir(DirectoryName)
    if(ret == False):
        print("It is not a directory")
        return
    
    Duplicate = {}

    for FolderName, SubFolderName,FileName in os.walk(DirectoryName):
        for fname in FileName:
            fname = os.path.join(FolderName,fname)
            checksum = Checksum(fname)
            if checksum in Duplicate:
                Duplicate[checksum].append(fname)
            else:
                Duplicate[checksum]=[fname]
    return Duplicate
        
def DeleteDuplicate(DirectoryName):

    Border = "-"*81

    Start_time = time.ctime()

    LogfolderBase = "/Users/omkarnagnure/Vaishnavi/Projects"
    LogFolder = os.path.join(LogfolderBase,"Logs")

    if not os.path.exists(LogFolder):
        os.makedirs(LogFolder, exist_ok=True)

    LogFileName = "DuplicateFileLogs%s.Log" %(time.ctime())
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")

    FullLogFileName = os.path.join(LogFolder,LogFileName)

    LogObj = open(FullLogFileName,'w')
    LogObj.write(Border+"\n")
    LogObj.write("---------------- Directory Automation - Removed Duplicate files -----------------\n")
    LogObj.write(Border+"\n\n")

    LogObj.write(f"Directory Scanned: {DirectoryName}\n")
    LogObj.write(f"Scan start time: {Start_time}\n")


    Mydict = Findduplicate(DirectoryName)

    result = list(filter(lambda x : len(x)>1 , Mydict.values()))
    Count = 0
    Cnt = 0

    for value in result:
        for subvalue in value:
            Count +=1
            if(Count>1):
                LogObj.write(f"Deleted file: {subvalue}\n")
                os.remove(subvalue)
                Cnt+=1
        Count = 0

    LogObj.write(f"Total number of deleted file is: {Cnt}\n")
    LogObj.write(f"Scan end time: {time.ctime()}\n\n")

    LogObj.write(Border+"\n")

def main():

    if (len(sys.argv) != 2):
        print("Invalid number of arguments")
        print("Usage: python DuplicateDirectory.py <DirectoryName>")
        print("Directory Name is the absolute path of directory")
        return
    
    DirectoryName = os.path.abspath(sys.argv[1])

    if DirectoryName in ["/", "/System", "/Users"]:
        print("Refusing to operate on critical system directory")
        return

    DeleteDuplicate(DirectoryName)

if __name__ == "__main__":
    main()

