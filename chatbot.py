from google import genai
client = genai.Client(api_key="AIzaSyCNv1g6Nr5YZcRg6hwHJ6xfwBY_TbKSDks")
print("welcome , how can i help u ?")
while True:
      user_input=input("You :")

      if user_input.lower() in ["bye","exit","goodbye","quit"]:
            print("chatbot :goodbye")
            break
 
      response = client.models.generate_content(
      model="gemini-2.0-flash", contents=[ "you are a helpful assistant" ,user_input]
                      
)
      print("chatbot :",response.text) 

      