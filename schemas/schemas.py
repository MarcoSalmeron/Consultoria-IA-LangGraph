from pydantic import BaseModel, Field
from typing import List

class AutosSchema(BaseModel):
    marca: str = Field(description="Marca del vehículo")
    modelo: str = Field(description="Nombre del modelo")
    version: str = Field(description="Versión del modelo")
    precio: float = Field(description="Precio aproximado en Pesos Mexicanos")
    fuente: str = Field(description="Fuente de la información")

class ReporteInvestigacion(BaseModel):
    vehiculos: List[AutosSchema]
    resumen_mercado: str = Field(description="Breve descripción del estado del mercado en México")