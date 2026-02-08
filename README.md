# Validador de YAMLs 

## Objetivo

Adicionar em um pipeline de CI/CD a validação de YAML onde algumas TAGs devem cumprir requisitos.
Onde deve ser exibido o motivo do pipeline ter falhado para o usuário. 


# Requisitos de Validação 

Nome da TAG: tags 

REQ001: Deve conter pelo menos 5 items  
REQ002: Não pode ter nenhum item fora do arquivo de parametrização  
REQ003: Deve respeitar a devida tipagem do dado.   
REQ004: Todos os itens devem estar em maisculo. 

Nome da TAG: dag  
REQ001: Deve ter ao menos 5 underlines "_"  
REQ002: Não pode conter dentro de underline mais do que 5 caracteres (deve utilizar abreviação)  
REQ003: Todos os itens devem estar em minisculo.   
REQ004: 


Lista de TAGs Obrigatórias 
- dag 
- text_md 
- tags 
- schedule 


## Estrutura do Projeto 

```txt
validador-yaml/
├── src/
│   ├── __init__.py
│   ├── engine.py          # Lógica de leitura do YAML e saída do pipeline
│   └── rules.py           # Definição das regras (REQ001, REQ002...)
├── config/
│   └── allowed_tags.yaml  # Seu arquivo de parametrização
├── tests/
│   ├── test_valid.py      # Casos que devem passar
│   └── test_invalid.py    # Casos que devem falhar
├── requirements.txt
└── README.md
```

## New Features 

- Verificar a partir de uma determinada pasta N arquivos 

