from langchain_unstructured import UnstructuredLoader

file_path = "0.LangChain技术生态介绍.pdf"

loader_local = UnstructuredLoader(
    file_path=file_path,
    strategy="hi_res",  # 高分辨率模式，支持复杂文档
    infer_table_structure=True,  # 自动解析表格结构
    ocr_languages="chi_sim+eng",  # 支持中英文 OCR
    ocr_engine="paddleocr"  # 指定 PaddleOCR 作为 OCR 引擎
)

docs_local = []
for doc in loader_local.lazy_load():
    docs_local.append(doc)

docs_local