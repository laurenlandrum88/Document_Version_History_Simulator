from enum import Enum
import random

#History description choices for randomized logic
class History(Enum):
    FIXEDSPELLING = "Fixed Spelling"
    EDITINTRO = "Edit Intro"
    UPDATEDFORMAT = "Updated Format"
    INSERTCHARTS = "Insert Charts"
    ADDCITATIONS = "Add Citations"
    ADDCONCLUSION = "Add Conclusion"

#Custom Node class that takes a document version number, time stamp, and description
class versionNode:
    def __init__(self, versionNumber, timeStamp, description):
        self.versionNumber = versionNumber
        self.timeStamp = timeStamp
        self.description = description
        self.next = None

#Custom Linked List class to chain together versionNodes into a Singly Linked List
class documentHistory:
    #Chain Constructor
    def __init__(self):
        self.head = None

    #Method that checks if Chain is Empty
    def is_empty(self):
        return self.head is None

    #Method that performs an deep copy of a documentHistory chain and returns the copied doucmentHistory chain
    def copy(self):
        if not self.head:
            print("Empty History")
            return None

        temp = versionNode(0, "", "")
        new_current_node = temp
        old_current_node = self.head

        copiedHistory = documentHistory()
        
        while old_current_node is not None:
            
            new_current_node.next = versionNode(old_current_node.versionNumber, old_current_node.timeStamp, old_current_node.description)
            copiedHistory.addVersion(new_current_node.next.versionNumber, new_current_node.next.timeStamp, new_current_node.next.description)
            
            new_current_node = new_current_node.next
            old_current_node = old_current_node.next
 
        return copiedHistory

    #Method that adds versionHistory to Chains
    def addVersion(self, versionNumber, timeStamp, description):
        new_node = versionNode(versionNumber, timeStamp, description)
        if not self.head:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    #Method that traverses documentHistory chain and prints version history
    def printHistory(self):
        current = self.head

        if current is None:
            print("Empty Version History")
            return

        while current:
            print(f"Version {current.versionNumber} ({current.timeStamp}): {current.description}")
            current = current.next
        
    #Method that traverses DocumentHistory chain, counts the VersionNodes, and returns the count for the given chain
    def getVersionCount(self):
        count = 0
        current = self.head
        while current is not None:
            count += 1
            current = current.next
        return count

#function that takes two DocumentHistory chains and returns the ordered combination of the two histories    
def mergeHistories(history1, history2):
    history1CurrNode = history1.head
    history2CurrNode = history2.head

    mergedHistory = documentHistory()
    
    while history1CurrNode is not None and history2CurrNode is not None:
        if history1CurrNode.versionNumber <= history2CurrNode.versionNumber:
            mergedHistory.addVersion(history1CurrNode.versionNumber, history1CurrNode.timeStamp, history1CurrNode.description)
            history1CurrNode = history1CurrNode.next
        else:
            mergedHistory.addVersion(history2CurrNode.versionNumber, history2CurrNode.timeStamp, history2CurrNode.description)
            history2CurrNode = history2CurrNode.next

    while history1CurrNode is not None:
        mergedHistory.addVersion(history1CurrNode.versionNumber, history1CurrNode.timeStamp, history1CurrNode.description)
        history1CurrNode = history1CurrNode.next

    while history2CurrNode is not None:
        mergedHistory.addVersion(history2CurrNode.versionNumber, history2CurrNode.timeStamp, history2CurrNode.description)
        history2CurrNode = history2CurrNode.next
        
    return mergedHistory

#Function that takes two DocumentHistory Chains one being the original history and the other being a deep copy
#The function removes a versionHistory Node from the chain while the copied Document History remains intact
def showIndependence(history1, history2):
        temp = documentHistory()
        
        current= history1.head
        while current.next:
            temp.addVersion(current.versionNumber, current.timeStamp, current.description)
            current = current.next
            if current.next == None:
                break
        history1 = temp

        history1.printHistory()
        print("\n")
        history2.printHistory()

#function that generates random versionHistory and fills tthe given singly linked DocumentHistory chains
def autoGenHistory(llObject1,llObject2):
    date = ""
    year = "2024-"
    month = "9-"
    day = 1
    date = year + month + str(day)

    versionNum = 1
    versionList = []
    choices1 = []
    choices2 = []
    for version in History:
        versionList.append(version)
        
    numVersionHistory = random.randint(3,6)
    
    llObject1.addVersion(versionNum,date,"Initial Creation")
    llObject2.addVersion(versionNum,date,"Initial Creation")
    while llObject1.getVersionCount() < numVersionHistory:
        versionNum += 1
        day += 1
        date = year + month + str(day)
        
        versionChoice1 = versionList[random.randint(0,len(versionList) - 1)]
        if versionChoice1 in choices1:
            while versionChoice1 in choices1:
                versionChoice1 = versionList[random.randint(0,len(versionList) - 1)]
        choices1.append(versionChoice1)

        versionChoice2 = versionList[random.randint(0,len(versionList) - 1)]
        if versionChoice2 in choices2:
            while versionChoice2 in choices2:
                versionChoice2 = versionList[random.randint(0,len(versionList) - 1)]
        choices2.append(versionChoice2)

        llObject1.addVersion(versionNum,date,versionChoice1.value)
        llObject2.addVersion(versionNum,date,versionChoice2.value)
        
    return llObject1, llObject2

#reusuable menu function for listing available choices for driver program
def mainMenu(opening):
    if opening == True:
        print("=== Welcome to Document History Modifier ===")
        print("1) Begin Document History Simulation")
        print("0) Exit Simulation")
    else:
        print("\n=== Document History Modifier ===")
        print("1) Print Histories")
        print("2) Deep Copy and Show Independence")
        print("3) Merge Existing Histories Into Another History Chain")
        print("4) Get Version Counts")
        print("0) Exit Simulation")
        
#main function for controlling the console based program
def main():
    opening = True
    acceptableChoices = [0,1,2,3,4]
    history1 = documentHistory()
    history2 = documentHistory()
    mergedHistory = documentHistory()
    
    while True:
        mainMenu(opening)
        choice = input("Choice: ")
        
        try:
            choice = int(choice);

            if (choice != 1 and choice != 0) and opening == True:
                print("Invalid Entry. Only Enter Values 0-1\n")
                continue
            elif choice not in acceptableChoices and opening == False:
                print("Invalid Entry. Only Enter Values 0-4\n")
                continue
        except ValueError:
            if opening == True:
                print("Invalid Entry. Only Enter Whole Numerical Values 0-1\n")
                continue
            elif opening == False:
                print("Invalid Entry. Only Enter Whole Numerical Values 0-4\n")
                continue
   
        if choice == 0:
            break;
        elif choice == 1:
            if opening == True:
                history1, history2 = autoGenHistory(history1,history2)

                print("\nStarting Histories:\n")
                print("History 1")
                history1.printHistory()
                print("\nHistory 2")
                history2.printHistory()
                opening = False
            else:
                print("\nExisting Histories:\n")
                print("History 1")
                history1.printHistory()
                print("\nHistory 2")
                history2.printHistory()
        elif choice == 2:
            historyChoice = random.randint(1,2)
            if historyChoice == 1:
                print("\nPerformed a Deep Copy of History 1: ")
                print("History 1 Contents:")
                history1.printHistory()
                print("\nHistory 1 Deep Copy Contents:")
                historyCopy = history1.copy()
                historyCopy.printHistory()
                print("\nNow Demonstrating Independence:")
                showIndependence(history1,historyCopy)
            else:
                print("\nPerformed a Deep Copy of History 2: ")
                print("History 2 Contents:")
                history2.printHistory()
                print("\nHistory 2 Deep Copy Contents:")
                historyCopy = history2.copy()
                historyCopy.printHistory()
                print("\nNow Demonstrating Independence:")
                showIndependence(history2,historyCopy)
        elif choice == 3:
            print("\nPrinting a Merged History or History 1 and History 2:")
            mergedHistory = mergeHistories(history1,history2)
            mergedHistory.printHistory()
        else:
            print("\nDisplaying Version Counts")
            history1.printHistory()
            print(f"Number of Versions in History 1: {history1.getVersionCount()}\n")
            history2.printHistory()
            print(f"Number of Versions in History 2: {history2.getVersionCount()}\n")
            if mergedHistory.is_empty():
                print("Merge Existing Histories first")
                continue
            else:
                print(f"Number of Versions in History 3: {mergedHistory.getVersionCount()}\n")
                mergedHistory.printHistory()
                
                
main()
