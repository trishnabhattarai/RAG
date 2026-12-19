from app.llm import llm
def retrived_texts_and_user_question(retrived_content, user_question):
    combined_retrived_text= "\n\n".join(
       each_point.payload["text"] 
       for each_point in retrived_content

    )

    prompt= f"""Answer below question based on avaliable document i.e. Trishna_Bhattarai_CV_AI.pdf and
if answer is not avaliable in document then say "I don't know.."

content: {combined_retrived_text}
question:{user_question}
"""   

    answer= llm.invoke(prompt) 
    return answer.content