from google import genai


client = genai.Client(api_key="apiKeyWhichWasIn(googleStudio)")


while True:
    question=input("you: ")

    if question.lower() == "exit":
        print("exiting the gemini model")
        break

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=question,
        )
        
    print("gemini: ", response.text)
