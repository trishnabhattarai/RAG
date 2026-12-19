from app.qdrant_vector_database import vector_database, collection_name
def semantic_retrival(user_question_embedding):
    top_k_result= vector_database.query_points(
        collection_name=collection_name,
        query= user_question_embedding,
        limit= 3
 
    )
    return top_k_result.points  