┌──────────────────────────┐
│         Usuário           │
│ (confeiteiro / gestor)    │
└──────────────┬───────────┘
               │
               ▼
       ┌─────────────────┐
       │     Frontend    │
       │  (Streamlit)    │
       └───────┬─────────┘
               │ API REST (FastAPI)
               ▼
       ┌──────────────────┐
       │  Camada de ML     │
       │ - Prophet          │
       │ - XGBoost          │
       │ - Recomendação     │
       └────────┬──────────┘
                │
                ▼
       ┌──────────────────┐
       │ Feature Store     │
       │  (Parquet/DB)     │
       └────────┬──────────┘
                │
                ▼
┌─────────────────────────────────────┐
│        Data Lake / DW               │
│ - Vendas                            │
│ - Ingredientes                      │
│ - Overheads                         │
│ - Tarifas elétricas                 │
└─────────────────────────────────────┘
