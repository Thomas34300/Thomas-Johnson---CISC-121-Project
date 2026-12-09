# Using Merge Sort for the Shuttle Stop Crowd Ranking Problem --- CISC-121-Project --- Thomas Johnson

The problem that I chose to solve is the "Shuttle Stop Crowd Ranking" problem. This problem requires me to sort through a list of shuttle stops and order them in terms of crowd count. I am then required to determine where to send an extra shuttle with this sorted data, as well as displaying the steps on how the data was sorted.

# Merge Sort

Merge Sort is a sorting algorithm that repeatedly halves itself until each sublist contains one element. Then it merges those sublists together in sorted order. I chose this sorting technique for this problem because it has a time complexity of O(n log n), making it effecient for sorting larger lists of shuttle stops. In addition to this, merge sort allows the application to record and display the sorting process step by step.

# Preconditions

Before the application can sort the shuttle stops, there are a few preconditions that must be satisfied.

1. Valid Stop Names: The stop names must be valid, meaning they cannot be empty.
2. Valid Input Counts: The input count must be a non-negative whole number.
3. Valid Input Format: The input format must be written in a way that the software understands. The format being: (Stop name), (Crowd Count)
4. Valid Stop Count: There must be at least one stop inputted in order for the application to be able to sort it.
5. Maximum Stop Count: The application only allows up to 100 shuttle stops in order to keep the data and visualization manageable.

# What the User Sees

When the user enters the data, they will see the following:

1. The input: The user's input will be visible to them.
2. Validation: The users input will be validated. If it is not valid, an error message will occur.
3. Sorting Process: The user will be able to see the step by step process of the merge sort.
4. Final Ranking: The user will then be given an output of the final, sorted ranking of the shuttle stops.
5. Final Recommendation: The user will be given the final recommendation on where to send the shuttle. If there is a tie as to where the shuttle should be sent, all tied shuttle stops will be displayed.

## Demo Screenshot of Test

The following screenshot displays how inputted data was ranked, the steps as to how it was ranked, along with the final recommendation as to where to send the extra shuttle.

<img width="1562" height="812" alt="image" src="https://github.com/user-attachments/assets/798ffb1f-182b-49f2-9240-6025403f3df4" />


## Problem Breakdown & Computational Thinking

(You can add a flowchart and write the four pillars of computational thinking briefly in bullets)

### Decomposition:

The application utilizes decomposition by dividing the input into two separate parts: the stop name, and the number of people at the stop. It then splits the problem into smaller, more manageable parts. First, after collecting and splitting the input, it will validate the input to make sure it fits the formatting and the number is realistic. It then uses merge sort to sort the data in descending order, while recording the merging steps. Finally, it then displays the result as well as a recommendation as to what stop the extra shuttle should go to.

### Pattern Recognition:

The technique I use to sort the shuttle stops, merge sort, utilizes a repeating pattern of dividing the list into two until each section only contains one stop. It then repeatedly compares the count of people at each stop and puts them back together in order. This process is repeated multiple times until the shuttle stops are ordered in descending order in terms of busyness. This process happens repeatedly, therefore is a pattern.

### Abstraction:

The application is set to only accept a maximum of 100 shuttle stops to keep the data manageable and easy to follow. The application focuses only on important data, such as the shuttle stop name, and a realistic number of people at the stop.

### Algorithms:

The application follows the subsequent algorithm:

1. The Input: The user enters their input, which is the shuttle stop name along with the amount of people currently at said shuttle stop.
2. Validation: The data inputted is checked for correct format to make sure that the given number is valid.
3. Processing: The program then uses merge sort to sort the shuttle stops in descending order in terms of busyness by splitting the array and comparing popularity counts.
4. Visualization and Output: The appication then records the merge sort steps, then displays both the recorded steps, the stops in descending order, and the recommendation as to where the extra shuttle should be sent, which is/are the shuttle stop(s) with the largest amount of people.

   <img width="361" height="1772" alt="Flowchart drawio" src="https://github.com/user-attachments/assets/7f5ae4fc-5ab6-4cb9-baa5-d680ead4865f" />

#Testing and Verification

### Normal Input:

<img width="1572" height="826" alt="image" src="https://github.com/user-attachments/assets/919ad5b5-b099-4b9a-ae98-6b7061011593" />

This is the expected output. The ordered list, the steps, and recommendation is outputted.

### Input With a Tie Output:

<img width="1557" height="812" alt="image" src="https://github.com/user-attachments/assets/53c3c32a-6b8f-41db-b9ea-3ecf98fd2c94" />

This is the expected output. The ordered list, the steps, and the recommendation informing the user of multiple ties is outputted.

### No Input

<img width="1566" height="821" alt="image" src="https://github.com/user-attachments/assets/4b110cb3-3c0e-4373-8bfa-793ca308052e" />

This is the expected output. Nothing is outputted.

### Erroneous Input (Shuttle Stop Name):

<img width="1567" height="821" alt="image" src="https://github.com/user-attachments/assets/41d96d14-f8c4-45c1-bc75-47260bd90eea" />

This is the expected output. An error message is outputted informing the user of an invalid stop name.

### Erroneous Input (Shuttle Stop Business):

<img width="1560" height="812" alt="image" src="https://github.com/user-attachments/assets/ef9d93c7-74ba-45fc-abd4-283d0aadb2b1" />

This is the expected output. An error message is outputted informing the user of and invalid crowd count.

### One Input:

<img width="1565" height="817" alt="image" src="https://github.com/user-attachments/assets/89f1f23f-f1d0-48f9-90e4-6fc7e6f86553" />

This is the expected output. The input is the only element in the sorted list, there are no merge sort steps as it's unnecessary, and the shuttle is recommended to go to the single stop.

### Testing Verdict:

The tests were a success, and all different scenarios worked as expected. The scenarios I tried are: Normal Input, Input With Expected Tie Output, No Input, Erroneous Input in terms of shuttle stop name, Erroneous Input in terms of shuttle stop busyness, and one input.

# Steps to Run

### Running Locally:

To run this application locally, the following is required: Python 3, Visual Studio Code (or equivalent), as well as the required Python packages listed in requirements.txt. Next, you must open the file in Visual Studio Code, then open the VS Terminal. After this, you must enter the following command to create a virtual environment: 

### python -m venv venv

Then, the virtual envornment must be activated with the following command:

### venv\Scripts\Activate.ps1

Then the required packages must be installed with the following command:

### pip install -r requirements.txt

Then to run the application the following command must be used:

### python app.py

Then, you must open your browser and visit: 

### http://localhost:7860

### Running on Render:

To run on Render, you must simply click the URL. The Render URL for the project is:

### https://thomas-johnson-cisc-121-project.onrender.com


# Sources Cited

#### Built-in functions. Python documentation. (n.d.). https://docs.python.org/3/builtins/functions.html 
#### Fellows, C. E. (2025, May 1). Computational thinking: Building executive function skills for success. Computer Science Teachers Association. 
#### https://csteachers.org/computational-thinking-building-executive-function-skills-for-success/ 
#### GeeksforGeeks. (2026a, September 19). Python arrays. https://www.geeksforgeeks.org/python/python-arrays/ 
#### GeeksforGeeks. (2026b, October 16). Merge sort. https://www.geeksforgeeks.org/dsa/merge-sort/ 
#### Merge sort algorithm. Programiz. (n.d.-a). https://www.programiz.com/dsa/merge-sort 
#### Python Max() | programiz. Programiz. (n.d.-b). https://www.programiz.com/python-programming/methods/built-in/max 
#### Python tutorial. W3Schools. (n.d.). https://www.w3schools.com/python/default.asp 
#### Team, G. (n.d.). Quickstart. https://gradio.app/guides/quickstart 
