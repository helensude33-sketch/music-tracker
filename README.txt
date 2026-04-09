Music Tracker Application (Python)

Student Name: Sude Helin Mete  
Student ID: P507296  
Course: IY499, Introduction to Programming  

Declaration  
I confirm that this assignment is my own work. Any online material I referred to is noted in comments, with a link included to the original source.

Program Description  
This project is a simple music tracking application written in Python. It is built as a command-line program that lets users keep a song collection tidy and easy to manage.

Songs can be added by typing in the title, the artist, and a rating from 1 to 10. The program keeps these details in lists and dictionaries, which helps with storing, organising, and updating the information. From the menu, users are able to display the full song list, look up a specific song by name, and sort songs according to rating.

There is also a playlist option. Users can create a playlist and then choose songs from the main collection to add into it, which makes the application feel closer to something you would actually use.

File handling is included as well. Users can save their song list to a file, then load it again later, so the collection is still there after closing the program.

To make the program more robust, it includes error handling. If someone enters the wrong type of input, for example letters where a number is expected, the program does not stop suddenly. Instead, it shows a clear error message and continues running.

A few extra features were added too, such as working out the average rating across songs and removing songs from the list. These improve the overall usability and show a wider range of programming skills.

Overall, this program demonstrates core programming concepts in practice, including functions, loops, conditionals, data structures, file handling, and input validation.

Libraries Used  
Only built-in Python features are used, no external libraries are required.

Installation Instructions  
1. Confirm Python is installed on your computer.  
2. Download or extract the project folder.  
3. Open the folder in Visual Studio Code, or another IDE that supports Python.  

How to Run the Program  
1. Open the project folder in your code editor.  
2. Open the file named main.py.  
3. Run the program from the terminal by typing: python main.py  
4. Use the on-screen menu to access the program’s features.  

Notes  
The program stores data in a file called songs.txt.  
Keep this file in the same folder as the program.  
If the file is missing, it will be created automatically the first time you save.