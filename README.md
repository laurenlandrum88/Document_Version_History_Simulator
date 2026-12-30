
# PROJECT TITLE:
Document Version History Simulator

---

## PROJECT DESCRIPTION:
The Document Version History Simulator is an object-oriented Python application that simulates and models a computers Document version history by using a singly linked list.
The purpose of the project is to strengthen understanding of linked list data structures.

---

## DATE:
7/18/2026

---

## AUTHORS:
Lauren Landrum

---

## FEATURES:
* Generate random version history chains
* Print the histories of existing chains
* Creates a deep copy of a chain and removes a node to show independence
* Merges existing history chains into another history chain
* Totals and prints the number of version histories available

---

## TECHNOLOGIES USED:
* Programming Language: Python
* Development Tools: PyCharm

---

## SCREENSHOTS:


---

## INSTALLATION:
1. Clone the repository
1. Navigate to project directory
1. Open the project file "Document_Version_History_Simulator.py" in a Python Compatible IDE such as VScode, Pycharm, etc. 
1. Once the project is open, run the Document_Version_History_Simulator.py file to begin project

---

## HOW TO USE:
1. Using prompts 1 to start the initial program and generate two random documentHistory singly linked lists or prompt zero to exit program
1. Use the next set of prompts to either print each history, create a deep copy of a version history chain, or merge existing histories and print them.
    i) To print number of versionNodes per document History, you must first create a merged list by choosing option 3 first
1. If User wants to end program at any time, return to main menu and enter 0

---

## TECHNICAL CONCEPTS DEMONSTRATED:
Linked List Data Structures: Created custom node and linked list classes to organize document data in order of creation into a singly linked list
Object Oriented Programming: Utilized custom classes and class methods to print document histories, create a deep copy and demonstrate its independence, merge existing histories into another history chain, and total and print version counts
Enums: Used Enums to create history descriptions for randomized history version Nodes
Deep Copy: Designed and implemented a deep copy method that creates a deep copy of a version history chain and one of the nodes is removed to show that the original chain and the copied chain are independent of each other
Error Handling: Used error handling to prevent invalid user input in the form of a input type mismatch or an input that does not match the ones listed

---

## CHALLENGES AND LESSONS LEARNED:
It was a challenge to figure out how to perform a deep copy in a language that I was not as versed in. I also struggled with understanding how to utilize error handing and loops to prevent the program from crashing due to unexpected user input. As a result of having access to assignment hints and researching the python documentation, I was able to confidently use error handling on different errors thrown and create a functioning deep copy method in another coding language

---

## PLANNED FEATURES:
* Create a user accessible interface for better readability
* Expand History description to include user entered content
* Utilize python specific encapsulation to protect data

