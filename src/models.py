from pydantic import BaseModel, Field, field_validator, ValidationInfo
from typing import List, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class DagCreateClusterEmr(BaseModel):
    name: str 
    is_spot: bool 
    auto_scaling: bool 
    wait_for_completion: bool 
    instance_type_master: str 
    instance_type_code: str 
    sizeingb: int

    @field_validator('is_spot', 'auto_scaling')
    @classmethod
    def validate_boolean_recommendations(cls, v: bool, info: ValidationInfo) -> bool:

        if not v:
            logger.warning(f"'{info.field_name}':'{v}' is not the recommend pattern.")
        
        return v 



class DagDetailDataModel(BaseModel):
    name: str = Field(..., max_length=100)
    tag: str = Field(..., max_length=200)
    owner: str = Field(..., max_length=100)
    doc_md: str
    schedule: Optional[str] = None
    depends_on_past: bool
    type_service: str
    create_cluster_emr: DagCreateClusterEmr

    @field_validator('type_service')
    @classmethod 

    def validate_type_service(cls, v: str) -> str: 
        
        if v != "emr_ec2": 
            logger.warning(f"type_service':'{v}' is not the recommended pattern. ")
        
        return v

    
    @field_validator('name')
    @classmethod
    def validate_undercore_count(cls, v: str) -> str: 
        if v.count('_') < 5:
            raise ValueError("The DAG must contain at least 5 undercores.")

        return v
    
    @field_validator('name')
    @classmethod
    def validate_segment_length(cls, v: str) -> str: 
        parts = v.split('_')
        for part in parts:
            if len(part) > 5: 
                raise ValueError(f"The section {part} exceeds 5 characters.")

        return v 

    @field_validator('tag')
    @classmethod
    def validate_content_tags(cls, v: str) -> List:

        itens = v.split(',')

        if len(itens) < 5:
            raise ValueError(f"At least 5 tags must be provided.")
        
        if len(itens) > 10: 
            raise ValueError(f"More than 10 tags were reported.")
        
        valid_itens_on_tag = ['VENDAS','CLOUD','DADOS','MARKETING','FINANCEIRO']
        
        for item in itens:
            if item.islower():
                raise ValueError(f"TAG: [{item}] must be uppercase.")
        
            if item not in valid_itens_on_tag:
                raise ValueError(f"TAG: [{item}] is not in the list of allowed TAGs.")
        

        return itens
            

class YamlDataModel(BaseModel):
    dag: DagDetailDataModel
    
            

        

    