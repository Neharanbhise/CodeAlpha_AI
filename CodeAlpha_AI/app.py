import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

with open('faqs.json') as f:
    faqs = json.load(f)

questions = [f['question'] for f in faqs]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(questions)

print("Chatbot Ready! Type 'exit' to stop")
while True:
    user = input("You: ")
    if user.lower() == 'exit':
        break
    user_vec = vectorizer.transform([user])
    scores = cosine_similarity(user_vec, vectors)
    best = scores.argmax()
    print("Bot:", faqs[best]['answer'])

#Install:
#pip install scikit-learn