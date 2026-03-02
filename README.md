# Product Assistant — SQL Query Agent

A conversational AI assistant that lets users query a product database using plain English. Built with **LangGraph**, **LangChain**, **Streamlit**, and powered by **Cohere Command A** hosted on **Oracle Cloud Infrastructure (OCI) Generative AI**.

---

## Features

- Chat interface — ask questions in natural language
- Automatically generates and executes Oracle SQL queries
- Self-corrects on query errors (retries up to 3 times)
- Searches across products, categories, warehouses, and inventory
- Dark blue UI built with Streamlit
- Agentic graph flow powered by LangGraph

---

##  Demo
![OverView](assets/demo_1.png)
![Chatting About Laptops](assets/demo_2.png)

---

## Database Schema

The app connects to an **Oracle Database** with 4 tables:

| Table | Description |
|---|---|
| `new_categories` | Product category names |
| `new_product_information` | Product names, descriptions, and prices |
| `new_warehouses` | Warehouse names and locations |
| `new_inventories` | Stock quantities per product per warehouse |

### Setup your database

1. Run [`schema.sql`](./schema.sql) to create the tables:
   ```sql
   @schema.sql
   ```

2. _(Optional)_ Load sample data to test the app without real products:
   ```sql
   @sample_data.sql
   ```

> The sample data includes 16 products across 10 categories (Laptops, Monitors, CPUs, Mobile Phones, etc.) and 3 warehouses.

---

## Requirements

- Python 3.10+
- Oracle Database (or any SQLAlchemy-compatible DB with minor adjustments)
- OCI account with access to **Generative AI** service
- OCI CLI configured locally (`~/.oci/config`)

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/abdallahelgabry/SQL-Query-Agent.git
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure credentials

```
edit `.env`:

```env
# Oracle DB
ORACLE_USER=your_db_user
ORACLE_PASSWORD=your_db_password
ORACLE_HOST=your_db_host
ORACLE_PORT="your_oracle_port"
ORACLE_SERVICE=your_service_name
OCI_COHERE_MODEL_ID=cohere.command-a-03-2025
OCI_CONFIG_PROFILE=DEFAULT
OCI_COMPARTMENT_ID=ocid1.compartment.oc1..your_compartment_id
OCI_SERVICE_ENDPOINT=https://inference.generativeai.us-chicago-1.oci.oraclecloud.com
```

### 4. Configure OCI CLI

Make sure your `~/.oci/config` file is set up with a valid `DEFAULT` profile.

### 5. Run the app

```bash
streamlit run app.py
```