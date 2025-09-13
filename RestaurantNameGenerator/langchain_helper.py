# langchain_helper.py (Updated to return a dictionary)

from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
# MODIFIED: Import RunnablePassthrough to help structure the output
from langchain_core.runnables import RunnablePassthrough

def generate_restaurant_name_and_items(cuisine):
    # --- LLM and Output Parser (no change) ---
    llm = ChatOllama(model="phi3", temperature=0.7)
    output_parser = StrOutputParser()

    # --- Chain 1: Generate Restaurant Name (no change) ---
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template = "I want to open a restaurant for {cuisine} food. Suggest fancy name for it. Return just the name, nothing else."
    )
    name_chain = prompt_template_name | llm | output_parser

    # --- Chain 2: Generate Food Items (no change) ---
    prompt_template_items = PromptTemplate(
        input_variables=["restaurant_name", "cuisine"],
        template="Suggest some food items for {restaurant_name} restaurant and its specialized in {cuisine} cuisine. Return it as a comma seperated list"
    )
    food_items_chain = prompt_template_items | llm | output_parser

    # ===================================================================
    # MODIFIED: This is the new chain that produces a dictionary as output
    # ===================================================================
    final_chain = RunnablePassthrough.assign(
        restaurant_name=name_chain
    ) | {
        "restaurant_name": lambda x: x["restaurant_name"],
        "menu_items": food_items_chain
    }


    # Invoke the final combined chain
    response = final_chain.invoke({"cuisine": cuisine})
    
    return response

if __name__ == '__main__':
    # The response will now be a dictionary
    response_dict = generate_restaurant_name_and_items("Mexican")
    print(response_dict)