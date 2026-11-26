from backend.app.services.user_loader import get_user
from backend.app.services.sql_query_generator import ask_sql_question
from backend.app.services.sql_answer_generator import generate_sql_answer

user = get_user("gc.sharma")

question = "Show me the 5 highest value contracts."

# Generate SQL and retrieve authorized records
sql_response = ask_sql_question(question, user)

# Generate a natural-language answer
answer = generate_sql_answer(
    question,
    sql_response["results"]
)

print("\nUser Question:")
print(question)

print("\nGenerated SQL:")
print(sql_response["sql"])

print("\nRecords Retrieved:")
print(sql_response["record_count"])

print("\nCounselBot Answer:")
print(answer)