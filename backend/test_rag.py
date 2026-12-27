
from app.services.rag_service import generate_answer


print("\nFINBASE AI CUSTOMER SUPPORT")
print("============================")

while True:

    question = input("\nAsk your question (type exit to stop): ")

    if question.lower().strip() == "exit":
        print("Thank you for using FinBase AI!")
        break

    if not question.strip():
        print("Please enter a question.")
        continue

    try:

        result = generate_answer(question)

        print("\nFinBase AI Answer:")
        print("-----------------")
        print(result["answer"])

        print("\nSources:")
        for source in result["sources"]:
            print(
                f"- {source['document']}, "
                f"Page {source['page']}"
            )

    except Exception as error:
        print("\nError:", str(error))
