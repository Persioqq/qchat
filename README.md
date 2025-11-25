# qchat

QChat is a simplier way to use the OpenAI's API for interacting with the models easily and for developing small agents.

```python
from qchat import QChat

chat = QChat('secret',
             'https://chat.maritaca.ai/api',
             'sabiazinho-3', 12000)

chat.add_system_role('Show the factorial of the number which the user will request.')
chat.add_user_question('5')
chat.add_assistant_response('120')
chat.add_user_question('What is the result that you have just shown?')
chat.complete()

print(chat) # This will show the entire chat!

```

## Usage
This library is very simple as I have told you. Let us take a look!

### Initialization

Follow this example

```python
chat = QChat('apis_secret',
             'apis_url',
             'apis_chosen_model', 12000) # The last parameter is the maximum value of tokens in which the chosen model may use.
```

### Interaction
QChat has some different functionalities as shown bellow.

```python
chat.add_system_role('Show the factorial of the number which the user will request.')
chat.add_user_question('5')
chat.add_assistant_response('120')
chat.add_user_question('What is the result that you have just shown?')
chat.complete() # This will complete the chat with the model's response

# These functions give a consecutive array of the messages.
print(chat.get_consecutive_roles_array()) 
print(chat.get_consecutive_messages_array())

print(chat) # This will print all chat's messages!
```

### Output

From those get_consecutive_array functions:

```python
['system', 'user', 'assistant', 'user', 'assistant']
['Show the factorial of the number which the user will request.', '5', '120', 'Which is the result that you have just shown?', 'The factorial of 5 is 120.']
```

From the print(chat) functionality:

    System:
    
    Show the factorial of the number which the user will request.
    
    User:
    
    5
    
    Assistant:
    
    120
    
    User:
    
    Which is the result that you have just shown?
    
    Assistant:
    
    The factorial of 5 is 120.

Thank you for the attetion!

