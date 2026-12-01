import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


class Chatbot:

    def __init__(self) -> None:
        self.messages=[]
        self.llm=OpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url="https://api.groq.com/openai/v1"
            )


    def bot(self,message):
        self.messages.append({'role':'user','content':message})
        response=self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.messages,
            temperature=1,
            max_tokens=100
            )
        response_text=response.choices[0].message.content
        self.messages.append({'role':'assistant','content':response_text})
        return response_text


    def chat(self):
        while True:
            user_input=input("ask something (type 'q' to terminate)")
            if user_input.strip().lower() == 'q':
                print('good luck')
                break
            bot_answer=self.bot(user_input)
            print(bot_answer)

def main() -> None:
    chatbot=Chatbot()
    chatbot.chat()


