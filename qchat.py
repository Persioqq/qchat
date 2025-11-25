import openai

class QChat:
    messages = []
    
    def __init__(self, key, url, model, max_tokens):

        self.client = openai.OpenAI(
            api_key=key,
            base_url=url,
        )
        
        self.model = model
        self.max_tokens = max_tokens

    def add_system_role(self, role):
        self.messages.append({'role': 'system', 'content': role})

    def add_user_question(self, question):
        self.messages.append({'role': 'user', 'content': question})
        
    def add_assistant_response(self, response):
        self.messages.append({'role': 'assistant', 'content': response})
    
    def complete(self):
        self.add_assistant_response(self.client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            max_tokens=self.max_tokens).choices[0].message.content)

    def get_consecutive_roles_array(self):
        consecutive_roles = []

        for i in self.messages:
            consecutive_roles.append(i['role'])

        return consecutive_roles
        
    def get_consecutive_messages_array(self):
        consecutive_messages = []

        for i in self.messages:
            consecutive_messages.append(i['content'])

        return consecutive_messages
    
    def __str__(self):
        final_string = ''
        
        for i in self.messages:
            if i['role'] == 'system':
                final_string += f'\033[1;31mSystem:\033[0;0m\n\n{i['content']}\n\n'
                
            elif i['role'] == 'user':
                final_string += f'\033[1;36mUser:\033[0;0m\n\n{i['content']}\n\n'

            elif i['role'] == 'assistant':
                final_string += f'\033[1;33mAssistant:\033[0;0m\n\n{i['content']}\n\n'

        return final_string
