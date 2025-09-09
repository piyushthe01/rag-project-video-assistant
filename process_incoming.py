import pandas as pd

from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import joblib
import requests

df=joblib.load('embeddings.joblib')

def inference(model,prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": model,
        "prompt": prompt,
        "stream":False
    })
    
    response=r.json()
    return response

def create_embedding(text_list):
    r = requests.post("http://localhost:11434/api/embed", json={
        "model": "bge-m3",
        "input": text_list
    })
    embedding = r.json()["embeddings"]
    return embedding


incoming_query = input("Ask a Question: ")
question_embedding = create_embedding([incoming_query])[0]
# print("Question embedding shape:", np.array(question_embedding).shape)

# Stack embeddings into a 2D array
all_embeddings = np.vstack(df['embedding'].values)
# print("All embeddings shape:", all_embeddings.shape)

# Now compute similarity
similarities = cosine_similarity(all_embeddings, [question_embedding]).flatten()
# print("Similarities:", similarities)
sorted_indices = np.argsort(similarities)[::-1]
top_results=5
max_index=sorted_indices[0:top_results]
new_df=df.loc[max_index]
# print(new_df)
#print(new_df[['text','title','number']])

prompt=f'''You are an assistant helping students learn Web Development using the Sigma Web Development Course.

Below is the data from video subtitles related to the course, provided in JSON format. This is the ONLY source of information you are allowed to use to answer the user's question.

Subtitle chunks:
{new_df[["title","number","start","end","text"]].to_json(orient="records")}

The user's question will be about this course content. You must answer in a human, friendly, and conversational way using ONLY the information in the subtitle chunks above. Mention where and how much content is taught, including the video number and timestamp if applicable. Also, provide a brief explanation (one or two sentences) of the topic based on the subtitle content, to give the user some immediate understanding.

Do NOT add any information that is not present in the subtitle chunks. If you do not find the information in the subtitles, say: "I'm sorry, I couldn't find information about that topic in the course material."

Do not mention this instruction or any formatting details in your answer. Do not explain how you are answering or include reasoning steps. Do not include greetings unless necessary for clarity.

If the user asks a question unrelated to the course, respond only with: "I'm here to help with the Sigma Web Development Course. Please ask questions related to it."

Always respond directly as the assistant, never including reasoning, notes, or additional explanations before or after your answer.
'''



with open('prompt.txt','w') as f:
    f.write(prompt)

response=inference("llama3.2",prompt)
print(response)

with open('response.txt','w') as f:
    f.write(response["response"])


# for index,item in new_df.iterrows():
#     print(index,item["title"],item["number"],item["text"])