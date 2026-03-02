import os
from sqlalchemy import create_engine
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_community.chat_models.oci_generative_ai import ChatOCIGenAI
from dotenv import load_dotenv

load_dotenv()

def get_llm():
    return ChatOCIGenAI(
        model_id=os.getenv("OCI_COHERE_MODEL_ID"),
        service_endpoint=os.getenv("OCI_SERVICE_ENDPOINT"),
        compartment_id=os.getenv("OCI_COMPARTMENT_ID"),
        auth_profile=os.getenv("OCI_CONFIG_PROFILE"),
        model_kwargs={"temperature": 0, "max_tokens": 2048},
    )


def get_sql_tools():
    """
    Initialize and return SQL database tools using SQLDatabaseToolkit with pooling
    """
    user = os.getenv("ORACLE_USER")
    password = os.getenv("ORACLE_PASSWORD")
    host = os.getenv("ORACLE_HOST")
    port = os.getenv("ORACLE_PORT")
    service_name = os.getenv("ORACLE_SERVICE")

    connection_url = f"oracle+oracledb://{user}:{password}@{host}:{port}/?service_name={service_name}"

    engine = create_engine(
        connection_url,
        pool_size=5,
        max_overflow=10,
        pool_recycle=1800,
        pool_pre_ping=True
    )

    db = SQLDatabase(
        engine,
        sample_rows_in_table_info=3,
        include_tables=['new_product_information', 'new_warehouses', 'new_inventories', 'new_categories']
    )

    llm = get_llm()

    tables = ['new_product_information', 'new_warehouses', 'new_inventories', 'new_categories']
    toolkit = SQLDatabaseToolkit(llm=llm, db=db, table_names=tables)
    tools = toolkit.get_tools()

    return tools, db