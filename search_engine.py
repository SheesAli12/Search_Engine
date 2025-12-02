from mailbox import linesep
from re import search
from bs4 import BeautifulSoup
import timeit
import os
from Trie import Trie
from LinkedList import CircularList
from BST import BST
from HashTable import HashTable
from AVL import AVL
import operator

class SearchEngine:
    def __init__(self,directory,mode):
        self.directory = directory
        self.mode = mode
        self.filelist = []
        fileCount = 0
        if self.mode == 1:
            totalTime = 0
            tempLinked = CircularList() 
            for filename in os.listdir(self.directory):
                fileCount += 1
                with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                    soup = BeautifulSoup(f,features="html.parser")
                    for script in soup(["script", "style"]):
                        script.extract() 
                    text = list(soup.get_text().split())
                    starttime = timeit.default_timer()
                    for i in text:
                        tempLinked.add(i)
                    time = timeit.default_timer() - starttime
                    totalTime += time
                    

            print(f"Files loaded successfully. {fileCount} URLs loaded from the folder in {totalTime} seconds")
        if self.mode == 2:
            totalTime = 0
            tempBST = BST() 
            for filename in os.listdir(self.directory):
                fileCount += 1
                with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                    soup = BeautifulSoup(f,features="html.parser")
                    for script in soup(["script", "style"]):
                        script.extract() 
                    text = list(soup.get_text().split())
                    starttime = timeit.default_timer()
                    for i in text:
                        tempBST.insertR(i)
                    time = timeit.default_timer() - starttime
                    totalTime += time
                    

            print(f"Files loaded successfully. {fileCount} URLs loaded from the folder in {totalTime} seconds")
        if self.mode == 3:
            totalTime = 0
            tempAVL = AVL() 
            for filename in os.listdir(self.directory):
                fileCount += 1
                with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                    soup = BeautifulSoup(f,features="html.parser")
                    for script in soup(["script", "style"]):
                        script.extract() 
                    text = list(soup.get_text().split())
                    starttime = timeit.default_timer()
                    for i in text:
                        tempAVL.insertR(i)
                    time = timeit.default_timer() - starttime
                    totalTime += time
            print(f"Files loaded successfully. {fileCount} URLs loaded from the folder in {time} seconds")

        if self.mode == 4:
            numberCount = 0
            totalTime = 0
            tempHash = HashTable() 
            for filename in os.listdir(self.directory):
                fileCount += 1
                with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                    soup = BeautifulSoup(f,features="html.parser")
                    for script in soup(["script", "style"]):
                        script.extract() 
                    text = list(soup.get_text().split())
                    starttime = timeit.default_timer()
                    for i in text:
                        numberCount += 1
                        tempHash.put(numberCount,i)
                    time = timeit.default_timer() - starttime
                    totalTime += time
            print(f"Files loaded successfully. {fileCount} URLs loaded from the folder in {time} seconds")
        
        if self.mode == 5:
            totalTime = 0
            tempTrie = Trie() 
            for filename in os.listdir(self.directory):
                fileCount += 1
                with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                    soup = BeautifulSoup(f,features="html.parser")
                    for script in soup(["script", "style"]):
                        script.extract() 
                    text = list(soup.get_text().split())
                    starttime = timeit.default_timer()
                    for i in text:
                        tempTrie.insert(i)
                    time = timeit.default_timer() - starttime
                    totalTime += time
            print(f"Files loaded successfully. {fileCount} URLs loaded from the folder in {time} seconds")
        

    
    def use_class(self):
        pass

    
    def search(self,term):
        if self.mode == 1:
            rankedList = self.selectLinked(term)
            return rankedList
        elif self.mode == 2:
            rankedList = self.selectBST(term)
            return rankedList
        elif self.mode == 3:
            rankedList = self.selectAVL(term)
            return rankedList
        elif self.mode == 4:
            rankedList= self.selectHash(term)
            return rankedList
        elif self.mode == 5:
            rankedList =self.selectTrie(term)
            return rankedList

    def selectLinked(self,term):
        self.filelist = []
        fileList = []
        for filename in os.listdir(self.directory):
            with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                soup = BeautifulSoup(f,features="html.parser")
                soup.extract() 
                text = soup.get_text()
                text=list(text.split())
                self.filelist.append(text)
                fileList.append(filename)
        tempList = []
        tempDict = {}
        countFile = 0
        totalTime = 0
        totalSearch = 0
        for i in self.filelist:
            tempClass = CircularList()
            for j in i:
                tempClass.add(j) 
            starttime = timeit.default_timer()  
            temp = tempClass.search(term)
            time = timeit.default_timer() - starttime
            totalTime += time
            totalSearch = temp + totalSearch
            tempDict[fileList[countFile]] = temp
            countFile += 1
        print(f"{totalSearch} result(s) found in {totalTime} seconds")

        if totalSearch != 0:
            sortedDict = dict( sorted(tempDict.items(), key=operator.itemgetter(1),reverse=True))
        
            for key in sortedDict:
                tempList.append(key)
        else:
            tempList = None

        return tempList

    def selectBST(self,term):
        self.filelist = []
        fileList = []
        for filename in os.listdir(self.directory):
            with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                soup = BeautifulSoup(f,features="html.parser")
                soup.extract() 
                text = soup.get_text()
                text=list(text.split())
                self.filelist.append(text)
                fileList.append(filename)
        tempList = []
        tempDict = {}
        countFile = 0
        totalTime = 0
        totalSearch = 0
        tempClass = BST()
        for i in self.filelist:
            for j in i:
                tempClass.insertR(j)
            starttime = timeit.default_timer() 
            temp = tempClass.inOrder(term)
            time = timeit.default_timer() - starttime
            totalTime += time
            totalSearch = temp + totalSearch
            tempDict[fileList[countFile]] = temp
            countFile += 1
        print(f"{totalSearch} result(s) found in {totalTime} seconds")

        if totalSearch != 0:
            sortedDict = dict( sorted(tempDict.items(), key=operator.itemgetter(1),reverse=True))
        
            for key in sortedDict:
                tempList.append(key)
        else:
            tempList = None
        return tempList
    
    def selectAVL(self,term):
        self.filelist = []
        fileList = []
        for filename in os.listdir(self.directory):
            with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                soup = BeautifulSoup(f,features="html.parser")
                soup.extract() 
                text = soup.get_text()
                text=list(text.split())
                self.filelist.append(text)
                fileList.append(filename)
        tempList = []
        tempDict = {}
        countFile = 0
        totalTime = 0
        totalSearch = 0
        for i in self.filelist:
            tempClass = AVL()
            for j in i:
                tempClass.insertR(j)
            starttime = timeit.default_timer()  
            temp = tempClass.search(term)
            time = timeit.default_timer() - starttime
            totalTime += time
            totalSearch = temp + totalSearch
            tempDict[fileList[countFile]] = temp
            countFile += 1
        print(f"{totalSearch} result(s) found in {totalTime} seconds")
        
        if totalSearch != 0:
            sortedDict = dict( sorted(tempDict.items(), key=operator.itemgetter(1),reverse=True))
        
            for key in sortedDict:
                tempList.append(key)
        else:
            tempList = None
        return tempList
    
    def selectHash(self,term):
        self.filelist = []
        fileList = []
        for filename in os.listdir(self.directory):
            with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                soup = BeautifulSoup(f,features="html.parser")
                soup.extract() 
                text = soup.get_text()
                text=list(text.split())
                self.filelist.append(text)
                fileList.append(filename)
        tempList = []
        tempDict = {}
        countFile = 0
        totalTime = 0
        numberCount = 0
        totalSearch = 0
        tempClass = HashTable()
        for i in self.filelist:
            for j in i:
                numberCount +=1
                tempClass.put(numberCount, j)
            starttime = timeit.default_timer()  
            temp = tempClass.searchNew(term)
            time = timeit.default_timer() - starttime
            totalTime += time
            totalSearch = temp + totalSearch
            tempDict[fileList[countFile]] = temp
            countFile += 1
        print(f"{totalSearch} result(s) found in {totalTime} seconds")

        if totalSearch != 0:
            sortedDict = dict( sorted(tempDict.items(), key=operator.itemgetter(1),reverse=True))
        
            for key in sortedDict:
                tempList.append(key)
        else:
            tempList = None
        return tempList
    
    def selectTrie(self,term):
        self.filelist = []
        fileList = []
        for filename in os.listdir(self.directory):
            with open(os.path.join(self.directory, filename), encoding = 'utf-8') as f:
                soup = BeautifulSoup(f,features="html.parser")
                soup.extract() 
                text = soup.get_text()
                text=list(text.split())
                self.filelist.append(text)
                fileList.append(filename)
        tempList = []
        tempDict = {}
        countFile = 0
        totalTime = 0
        totalSearch = 0
        tempClass = Trie()
        for i in self.filelist:
            for j in i:
                tempClass.search(j)
            starttime = timeit.default_timer()  
            temp = tempClass.search(term)
            time = timeit.default_timer() - starttime
            totalTime += time
            totalSearch = temp + totalSearch
            tempDict[fileList[countFile]] = temp
            countFile += 1
        print(f"{totalSearch} result(s) found in {totalTime} seconds")

        if totalSearch != 0:
            sortedDict = dict( sorted(tempDict.items(), key=operator.itemgetter(1),reverse=True))
        
            for key in sortedDict:
                tempList.append(key)
        else:
            tempList = None
        return tempList
    
