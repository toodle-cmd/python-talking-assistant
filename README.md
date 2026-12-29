# Python Talking Assistant 

## About the Project

This is a beginner-friendly Python Talking Assistant created using Python. I built this project to practise Python programming and learn how text-to-speech functionality works.

The assistant can:

- Greet the user by their name.
- Ask the user what they want to know.
- Check whether the user's message contains the word "time".
- Display and speak the current time if the user asks about time.
- Give a sorry message if it doesn't recognise the question.

**Note:** Currently, this assistant can only respond to questions related to time. It does not understand general questions.

## Technologies Used

- Python
- pywin32
- Windows SAPI (Speech API)
- datetime module

## Libraries Used

```python
import win32com.client as w
from datetime import datetime
```

- **win32com.client:** Connects Python with Windows COM components to use the Windows speech feature.
- **datetime:** Used to get the current date and time.

## How to Run

1. Install Python on your Windows computer.
2. Install the required package:

```bash
pip install pywin32
```

3. Save the Python code as `talking_assistant.py`.
4. Run the program:

```bash
python talking_assistant.py
```

## What I Learned

While building this project, I learned:

- How to import Python modules.
- How to use `win32com.client` with an alias.
- How to create a speech object using `Dispatch()`.
- How to use the `speak()` method for text-to-speech.
- How to take user input using `input()`.
- How to work with strings and variables.
- How to use `if-else` conditional statements.
- How to use `lower()` to make text checking case-insensitive.
- How to get and format the current time using `datetime`.

## Future Improvements

- Add more types of questions and answers.
- Add more conditions to respond to different messages.
- Make the assistant more interactive.
- Add more useful features in the future.

## Note

This is my beginner-level Python project, created for learning and practice. It uses Windows Speech API and is designed for Windows systems.


## output screenshot
![Python Talking Assistant output](output.png)
