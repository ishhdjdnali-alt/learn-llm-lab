import dotenv
import os
from openai import OpenAI
import tiktoken
dotenv.load_dotenv()


class Chatbot:

    def __init__(self) -> None:
        self.messages=[{'role':'system','content':'you are a helpful assistant.'}] 
        self.llm=OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
            )
        self.total_tokens=0
        self.input_tokens=0
        self.output_tokens=0

    def bot(self,message):

        self.messages.append({'role':'user','content':message})
        response=self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.messages,
            temperature=1,
            max_tokens=100,
            stream=True
            )
        response_text=''
        for chunk in response:
            if chunk.choices:
                delta=chunk.choices[0].delta.content
                if delta:
                    print(delta,end='',flush=True)
                    response_text+=delta
            if chunk.usage:
                self.total_tokens=self.total_tokens+chunk.usage.total_tokens
                self.input_tokens=self.input_tokens+chunk.usage.prompt_tokens
                self.output_tokens=self.output_tokens+chunk.usage.completion_tokens

        self.messages.append({'role':'assistant','content':response_text})

    def chat(self):

        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            user_input=input("ask something (type 'q' to terminate)")
            if user_input.strip().lower() == 'q':
                print('good luck')
                break
            token_count = len(encoding.encode(user_input))
            if token_count > 10 :
                print('your prompt exceed the limit. try a shorter one please.')
                continue

            self.bot(user_input)
            
    def report(self):
        for message in self.messages:
            print(message['content'])
        print(f"Consumed tokens:{self.total_tokens}")
        print(f"${(self.input_tokens * 0.05 + self.output_tokens * 0.8)/1_000_000}")


def main() -> None:
    chatbot=Chatbot()
    chatbot.chat()
    chatbot.report()


