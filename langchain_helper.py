from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableMap
from langchain_core.runnables import RunnablePassthrough

llm = OllamaLLM(model="llama3:8b",temperature=0.5)

def generate_restaurant_name_and_items(cuisine):
    prompt_template_name = PromptTemplate(
    input_variables=['cuisine'],
    template="I want to open a restaurant for {cuisine} food. Suggest only one name for this. You need to provide only name and not its explanation or other extra text.")

    name_chain = prompt_template_name | llm   # Chain1 for resto name


    prompt_template_items = PromptTemplate(
    input_variables=['restaurant_name'],
    template="Suggest some menu items for {restaurant_name}, You should write each item in a new line.")

    items_chain = prompt_template_items | llm    # Chain2 for food items

    # sequential Chain
    
    # sequential = (
    #     RunnableMap({"restaurant_name": name_chain}) |
    #     RunnableMap({"Menu_items": items_chain})
    # )
    
    sequential = (
    #RunnableMap({"restaurant_name": name_chain,"cuisine": RunnablePassthrough()}) 
    RunnableMap({"restaurant_name": name_chain}) |
    RunnableMap({"restaurant_name": RunnablePassthrough(),"Menu_items": items_chain})
)
    response = sequential.invoke({'cuisine':cuisine})
    return response
    



#if __name__=="__main__":
#   print(generate_restaurant_name_and_items("Indian"))