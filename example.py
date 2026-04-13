from qchat import OpenAI

print('Persioqq')

chat = OpenAI('secret',
             'https://chat.maritaca.ai/api',
             'sabiazinho-3', 12000)

chat.add_system_role('Show the factorial of the number which the user will request.')
chat.add_user_question('5')
chat.add_assistant_response('120')
chat.add_user_question('What is the result that you have just shown?')
chat.complete()

print(chat.get_consecutive_roles_array())
print(chat.get_consecutive_messages_array())
print(chat)

chat.clean_context()
chat.add_user_question('3')
chat.complete()
print(chat)
