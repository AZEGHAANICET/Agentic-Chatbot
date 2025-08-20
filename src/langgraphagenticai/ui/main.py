import streamlit as st
from src.langgraphagenticai.LLMS.ollamallm import OllamaLLM
from src.langgraphagenticai.graph.graph_builder import GraphBuilder
from src.langgraphagenticai.ui.streamlit.displayresults import DisplayResultsStreamlit
from src.langgraphagenticai.ui.streamlit.loadui import LoadStreamlit

def load_langgraph_agenticai_app():
    """"

    """
    ui = LoadStreamlit()
    user_input = ui.load_streamlit_ui()

    if not user_input:
        st.error("Please load the streamlit UI")
        return

    user_message = st.chat_input("Enter your message")

    if user_message:
        try:
            ollama_llm = OllamaLLM(user_input)
            model = ollama_llm.get_llm_model()

            if not model:
                st.error("Error: LLM model cloud not be found")
                return
            usecase = user_input.get("selected_usecase")
            graph_builder  = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                DisplayResultsStreamlit(usecase, graph, user_message).display_result_on_ui()
            except Exception as e:
                st.error(f"Error: Graph set up failed {e}")
                return


        except Exception as e:
            raise  ValueError