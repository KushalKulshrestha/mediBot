#1 step
import os
GROQ_API_KEY=os.environ.get("GROQ_API_KEY")

# 2nd steps

#import base64

#image_path="acne.jpg"
#image_file=open(image_path,"rb")
#encoded_image=base64.b64decode(image_file.read()).decode('utf_8')

import base64

with open("acne.jpg", "rb") as image_file:
    encoded_image = base64.b64encode(image_file.read()).decode("utf-8")  # encode, then decode to str

print(encoded_image[:100])  # print first 100 chars


#3rd Step
from groq import Groq

client = Groq()
query = "is there somrthing worng with this"
model="meta-llama/llama-prompt-guard-2-86m"
client=Groq()  
messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text", 
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                },
            ],
        }]
chat_completion=client.chat.completions.create(
        messages=messages,
        model=model
    )
print(chat_completion)