import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


def main():
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("Error: GOOGLE_API_KEY not found in environment variables")
        print("Create a .env file with: GOOGLE_API_KEY=your-key-here")
        return

    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.5)

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful assistant that explains concepts simply."),
        ("user", "{input}")
    ])

    chain = prompt | llm | StrOutputParser()

    question = "What is prompt engineering in 2 sentences?"
    print(f"Question: {question}\n")

    response = chain.invoke({"input": question})
    print(f"Response: {response}")


if __name__ == "__main__":
    main()
