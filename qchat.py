import openai
from maritalk import count_tokens
import ollama

class QChat:
    messages = []

    def add_system_role(self, role):
        self.messages.append({'role': 'system', 'content': role})

    def add_user_question(self, question):
        self.messages.append({'role': 'user', 'content': question})

    def add_user_image(self, question, paths):
        self.messages.append({'role': 'user', 'content': question, "images": paths})
        
    def add_assistant_response(self, response):
        self.messages.append({'role': 'assistant', 'content': response})

    def complete(self):
        pass

    def clean_context(self):
        self.messages = [self.messages[0]]

    def remove_last_user_input(self):
        roles = self.get_consecutive_roles_array()
        
        for i in range(1, len(roles)):
            if roles[-i] == 'user':
                self.messages.pop(len(self.messages)-i)
                break
                                  
    def remove_last_assistant_output(self):
        roles = self.get_consecutive_roles_array()
        
        for i in range(1, len(roles)):
            if roles[-i] == 'assistant':
                self.messages.pop(len(self.messages)-1)
                break

    def retry(self):
        self.remove_last_assistant_output()
        self.complete()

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

class OpenAI(QChat):
    def __init__(self, key, url, model, max_tokens):

        self.client = openai.OpenAI(
            api_key=key,
            base_url=url,
        )
        
        self.model = model
        self.max_tokens = max_tokens
    
    def complete(self):
        self.add_assistant_response(self.client.chat.completions.create(
            model=self.model,
            messages=self.messages,
            max_tokens=self.max_tokens).choices[0].message.content)

class MaritacaAI(OpenAI):
    prices = {
        "sabia-4": {"input": 5/1000000, "output": 20/1000000},
        "sabiazinho-4": {"input": 1/1000000, "output": 4/1000000},
    }
    
    def count_spended_tokens(self):
        total = 0

        for i in self.messages:
            total += count_tokens(i['content'], model=self.model)

        return total

    def calculate_estimated_cost(self):
        return ((self.prices[self.model]["input"] + self.prices[self.model]["output"])/2) * self.count_spended_tokens()


class Ollama(QChat):
    
    def __init__(self, model):
        self.model = model

    def complete(self):
        self.add_assistant_response(ollama.chat(model=self.model, messages=self.messages)['message']['content'])


        
