import pytest 
from pydantic import ValidationError 
from models import YamlDataModel, DagDetailDataModel

@pytest.fixture
def valid_data():
    return {
        "dag": {
            # 5 underscores, blocos: 'ext', 'db', 'sales', 'fct', 'v1', 'prod' (todos <= 5 chars)
            "name": "ext_db_sales_fct_v1_prod", 
            "tag": "VENDAS,CLOUD,DADOS,MARKETING,FINANCEIRO", # 5 itens
            "owner": "Squad de BI",
            "doc_md": "Este pipeline processa os dados de faturamento mensal.",
            "schedule": "0 5 * * *",
            "depends_on_past": False,
            "type_service": "emr_ec2",
            "create_cluster_emr": {
                "name": "create_cluster_emr", 
                "is_spot": True, 
                "auto_scaling": True, 
                "wait_for_completion": True, 
                "instance_type_master": "r5.xlarge",
                "instance_type_code": "r5.xlarge", 
                "sizeingb": 120
            }
        }
    }

def test_valid_model_success(valid_data): 
    model = YamlDataModel(**valid_data)
    assert model.dag.name == "ext_db_sales_fct_v1_prod"


def test_dag_insufficient_underscores(valid_data):
    valid_data["dag"]["name"] = "dag_muito_curta" # Apenas 2 underscores
    with pytest.raises(ValidationError, match="The DAG must contain at least 5 undercores."):
        YamlDataModel(**valid_data)


def test_dag_segment_too_long(valid_data):
    valid_data["dag"]["name"] = "ext_database_sales_fct_v1_prod" # 'database' tem 8 chars
    with pytest.raises(ValidationError, match="exceeds 5 characters."):
        YamlDataModel(**valid_data)

def test_tags_min_items(valid_data):
    valid_data["dag"]["tag"] = "apenas,tres,itens"
    with pytest.raises(ValidationError, match="At least 5 tags must be provided."):
        YamlDataModel(**valid_data)

def test_tags_max_items(valid_data):
    valid_data["dag"]["tag"] = f"item," * 12
    with pytest.raises(ValidationError, match="More than 10 tags were reported."):
        YamlDataModel(**valid_data)

def test_tags_not_in_list_allowed(valid_data):
    valid_data["dag"]["tag"] = f"ITEM_NOT_IN_LIST1,VENDAS,CLOUD,DADOS,MARKETING,FINANCEIRO"
    with pytest.raises(ValidationError, match="is not in the list of allowed TAGs."):
        YamlDataModel(**valid_data)

def test_lowcase_on_list(valid_data):
    valid_data["dag"]["tag"] = f"VENDAS,CLOUD,DADOS,markting,FINANCEIRO"
    with pytest.raises(ValidationError, match="must be uppercase."):
        YamlDataModel(**valid_data)


#--- TESTES DE CAMPOS OBRIGATÓRIOS ---
def test_missing_required_fields():
    with pytest.raises(ValidationError) as excinfo:
            DagDetailDataModel(dag={}) #type: ignore
    
    errors = excinfo.value.errors()
    
    # Extraímos apenas os nomes dos campos que falharam
    missing_fields = [err['loc'][-1] for err in errors]
    
    assert "name" in missing_fields
    assert "tag" in missing_fields
    assert "doc_md" in missing_fields
    assert "owner" in missing_fields